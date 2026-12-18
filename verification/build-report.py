#!/usr/bin/env python3
"""
Build the endpoint matrix report from per-site validation outputs.

Writes two files into the output directory:
  full-report.md  Markdown matrix for people reading the repository.
  summary.json    The same results for programs (the console /sites pages).

With --write-index, also (re)writes <results-root>/index.json, which lists the
available API versions and their latest and historical summaries. Given only
--write-index (no --official-schema), it writes the index and nothing else.
"""

import argparse
import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
import yaml

DEFAULT_OUTPUT_DIR = Path(__file__).parent / "output"
GROUP_ORDER = ["facility", "status", "account", "compute", "filesystem", "storage", "task"]
HTTP_METHODS = {"get", "put", "post", "delete", "patch", "head", "options", "trace"}
SUMMARY_SCHEMA_VERSION = 1
DETAIL_LIMIT = 2000
# Statuses whose cells carry a detail text explaining the result.
PROBLEM_STATUSES = {"FAIL", "PARTIAL", "NOT_IMPLEMENTED", "EXTRA-FAIL"}

GROUP_RANK = {name: i for i, name in enumerate(GROUP_ORDER)}
UNKNOWN_RANK = len(GROUP_RANK)
API_PATH_RE = re.compile(r"^/api/v\d+/([^/]+)")


def api_group(path: str) -> str:
    """Return the API group of a path (/api/v2/<group>/...), or '' if none."""
    match = API_PATH_RE.match(path)
    return match.group(1) if match else ""


def api_sort_key(op: str):
    """Sort operations by API group first, then by full path. Unknown groups go last."""
    try:
        _, path = op.split(" ", 1)
    except ValueError:
        return (UNKNOWN_RANK, op)
    return (GROUP_RANK.get(api_group(path), UNKNOWN_RANK), path)


def load_schema(schema_path):
    """Load an OpenAPI document from a JSON or YAML file."""
    with open(schema_path, encoding="utf-8") as fd:
        try:
            return json.load(fd)
        except json.JSONDecodeError:
            fd.seek(0)
            return yaml.safe_load(fd)


def load_official_operations(schema):
    """Return {"METHOD /path": operationId} for every operation in the schema."""
    ops = {}
    for path, methods in schema.get("paths", {}).items():
        for method, op in methods.items():
            if method.lower() in HTTP_METHODS:
                ops[f"{method.upper()} {path}"] = (op or {}).get("operationId", "")
    return ops


def detect_api_version(ops):
    """Guess the API version (v1, v2) from the official operation paths."""
    for op in ops:
        match = re.search(r" /api/(v\d+)/", op)
        if match:
            return match.group(1)
    return ""


def failure_detail(text: str) -> str:
    """
    Keep the readable part of a schemathesis failure: the failure list,
    response excerpt and curl reproduction, without the Python traceback.
    """
    if not text:
        return ""
    start = text.find("Schemathesis found")
    body = text[start:] if start >= 0 else text
    lines = []
    for line in body.splitlines():
        line = re.sub(r"^\s*\|\s?", "", line)
        if line.lstrip().startswith(("(", "+-", "+--")) and "sub-exception" in line:
            break
        lines.append(line.rstrip())
    detail = "\n".join(lines).strip()
    if len(detail) > DETAIL_LIMIT:
        detail = detail[:DETAIL_LIMIT] + "\n[truncated]"
    return detail


def parse_junit(xml_file):
    """
    Parse JUnit XML results.

    Returns {"METHOD /path": {"status": PASS|FAIL|SKIP, "detail": str}} and the
    run timestamp of the test suite (or "").
    """
    results = {}
    if not xml_file.exists():
        return results, ""

    root = ET.parse(xml_file).getroot()
    suite = root if root.tag == "testsuite" else root.find("testsuite")
    timestamp = suite.attrib.get("timestamp", "") if suite is not None else ""

    for testcase in root.iter("testcase"):
        name = testcase.attrib.get("name", "")
        if "[" not in name or "]" not in name:
            continue
        op = name.split("[", 1)[1].rsplit("]", 1)[0]

        problem = testcase.find("failure")
        if problem is None:
            problem = testcase.find("error")
        if problem is not None:
            detail = failure_detail(problem.text or "") or problem.attrib.get("message", "")
            results[op] = {"status": "FAIL", "detail": detail}
        elif testcase.find("skipped") is not None:
            results[op] = {"status": "SKIP", "detail": testcase.find("skipped").attrib.get("message", "")}
        else:
            results[op] = {"status": "PASS", "detail": ""}

    return results, timestamp


def parse_json(json_file, default):
    """Load a JSON file, or return default when it does not exist."""
    if not json_file.exists():
        return default
    with open(json_file, encoding="utf-8") as f:
        return json.load(f)


def op_keys(items):
    """Turn compliance entries into {"METHOD /path"} keys."""
    return {f"{item['method']} {item['path']}" for item in items}


def responses_of(json_file):
    """Load the {"METHOD /path": {"<code>|error": n}} map api-validator.py writes."""
    return parse_json(json_file, {}).get("operations", {})


def classify(result, responses):
    """
    Turn one schemathesis result into a matrix status, using the HTTP status
    codes the operation answered with:

      PASS             checks passed and no request was answered 501
      NOT_IMPLEMENTED  every answer was 501 Not Implemented
      PARTIAL          checks passed but some requests were answered 501, or
                       checks failed but the operation answered below 500 at
                       least once (for example an undocumented 429, a schema
                       mismatch, an unsupported parameter)
      FAIL             checks failed and the operation never answered below 500
                       (only server errors, timeouts or no response)

    Results without response data (runs before api-validator.py recorded it)
    keep the plain schemathesis status.
    """
    status = result.get("status")
    if status not in ("PASS", "FAIL") or not responses:
        return status
    answered = {int(code): n for code, n in responses.items() if code.isdigit()}
    not_implemented = answered.get(501, 0)
    if answered and not_implemented == sum(answered.values()):
        return "NOT_IMPLEMENTED"
    if status == "PASS":
        return "PARTIAL" if not_implemented else "PASS"
    return "PARTIAL" if any(code < 500 for code in answered) else "FAIL"


def responses_note(responses):
    """Explain a PARTIAL or NOT_IMPLEMENTED result that schemathesis passed."""
    answered = sum(n for code, n in responses.items() if code.isdigit())
    not_implemented = responses.get("501", 0)
    if not_implemented == answered:
        return f"Answered 501 Not Implemented to every request ({answered} sent)."
    return f"Answered 501 Not Implemented to {not_implemented} of {answered} requests."


def load_site(site_dir: Path):
    """Collect everything known about one site directory."""
    host = site_dir.name
    meta = parse_json(site_dir / "site.json", {})
    spec = parse_json(site_dir / "spec.compliance.json", {"present": [], "missing": [], "extra": []})
    local, local_ts = parse_junit(site_dir / "local.xml")
    official, official_ts = parse_junit(site_dir / "official.xml")
    # Result directories from before site.json existed only hold test output,
    # so a site with any test output counts as supported.
    has_output = any((site_dir / f).exists() for f in ("spec.compliance.json", "local.xml", "official.xml"))
    return {
        "host": host,
        "name": meta.get("name") or host,
        "base_url": meta.get("base_url") or spec.get("base_url", ""),
        "supported": meta.get("supported", has_output),
        "reason": meta.get("reason", "" if has_output else "no results"),
        "spec_url": meta.get("spec_url") or spec.get("facility_schema_url", ""),
        "spec_version": meta.get("spec_version", ""),
        "tested_at": meta.get("checked_at") or official_ts or local_ts,
        "test_level": meta.get("test_level", ""),
        "rate_limit": meta.get("rate_limit", ""),
        "local": local,
        "official": official,
        "local_responses": responses_of(site_dir / "local.responses.json"),
        "official_responses": responses_of(site_dir / "official.responses.json"),
        "present": op_keys(spec.get("present", [])),
        "missing": op_keys(spec.get("missing", [])),
        "extra": op_keys(spec.get("extra", [])),
        "files": sorted(p.name for p in site_dir.iterdir() if p.is_file()),
    }


def site_sort_key(site):
    """Reference implementation (localhost) first, then sites by name."""
    local = site["host"].startswith(("127.0.0.1", "localhost"))
    return (0 if local else 1, site["name"].lower())


def in_site_spec(site, op):
    """
    True if the compliance check found official operation op in the site's spec.
    Operations the check did not list (official spec changed since the run)
    count as missing. Without any compliance data, assume present.
    """
    if site["present"] or site["missing"]:
        return op in site["present"]
    return True


def compliance_status(site, op):
    """Spec compliance cell: is the official operation in the site's spec."""
    if not site["supported"]:
        return "UNSUPPORTED"
    return "PASS" if in_site_spec(site, op) else "NOT_IMPLEMENTED"


def test_status(site, kind, op):
    """Classified schemathesis status of op in the official or local run, or None."""
    result = site[kind].get(op)
    if result is None:
        return None
    return classify(result, site[f"{kind}_responses"].get(op, {}))


def official_status(site, op):
    """Official-spec schemathesis cell. SKIP: in the site's spec but no test result."""
    if not site["supported"]:
        return "UNSUPPORTED"
    if not in_site_spec(site, op):
        return "NOT_IMPLEMENTED"
    return test_status(site, "official", op) or "SKIP"


def local_status(site, op):
    """Site-spec schemathesis cell; extras are operations not in the official spec."""
    if not site["supported"]:
        return "UNSUPPORTED"
    if op in site["extra"]:
        status = site["local"].get(op, {}).get("status")
        return {"PASS": "EXTRA-PASS", "FAIL": "EXTRA-FAIL"}.get(status, "EXTRA")
    if op in site["missing"]:
        return "NOT_IMPLEMENTED"
    return test_status(site, "local", op) or "-"


def badge(status: str):
    """Return a markdown badge for the given status."""
    mapping = {
        "PASS": "badge-pass",
        "FAIL": "badge-fail",
        "SKIP": "badge-skip",
        "PARTIAL": "badge-partial",
        "NOT_IMPLEMENTED": "badge-not-implemented",
        "EXTRA": "badge-extra",
        "EXTRA-PASS": "badge-extra-pass",
        "EXTRA-FAIL": "badge-extra-fail",
        "UNSUPPORTED": "badge-unsupported",
    }
    return f"![][{mapping[status]}]" if status in mapping else status


def count(statuses):
    """Count statuses into a {status: n} dict."""
    out = {}
    for status in statuses:
        out[status] = out.get(status, 0) + 1
    return out


def build_summary(api_version, official_schema, official_ops, sites, all_local_ops, now):
    """Build the machine-readable summary.json payload."""
    payload_sites = []
    for site in sites:
        operations = {}
        for op in sorted(set(official_ops) | all_local_ops, key=api_sort_key):
            entry = {}
            if op in official_ops:
                entry["compliance"] = compliance_status(site, op)
                entry["official"] = official_status(site, op)
            entry["local"] = local_status(site, op)
            if entry["local"] == "-":
                del entry["local"]
            for kind in ("official", "local"):
                responses = site[f"{kind}_responses"].get(op)
                if responses and op in site[kind]:
                    entry[f"{kind}_responses"] = responses
                if entry.get(kind) not in PROBLEM_STATUSES:
                    continue
                # Only failed tests carry useful text; a skip says "not in facility spec".
                result = site[kind].get(op, {})
                detail = result.get("detail") if result.get("status") == "FAIL" else ""
                if not detail and responses and entry[kind] in ("PARTIAL", "NOT_IMPLEMENTED"):
                    detail = responses_note(responses)
                if detail:
                    entry[f"{kind}_detail"] = detail
            if entry:
                operations[op] = entry

        official_cells = [official_status(site, op) for op in official_ops]
        payload_sites.append({
            "name": site["name"],
            "host": site["host"],
            "base_url": site["base_url"],
            "supported": site["supported"],
            "reason": site["reason"],
            "spec_url": site["spec_url"],
            "spec_version": site["spec_version"],
            "tested_at": site["tested_at"],
            "test_level": site["test_level"],
            "rate_limit": site["rate_limit"],
            "totals": {
                "compliance": count(compliance_status(site, op) for op in official_ops),
                "official": count(official_cells),
                "local": count(s for s in (local_status(site, op) for op in all_local_ops) if s != "-"),
                "extra_operations": len(site["extra"]),
            },
            "reports": {
                kind: f"{site['host']}/{kind}.html" for kind in ("spec", "official", "local")
                if f"{kind}.html" in site["files"]
            },
            "operations": operations,
        })

    return {
        "schema_version": SUMMARY_SCHEMA_VERSION,
        "api_version": api_version,
        "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "official_schema": official_schema,
        "official_operations": [
            {"operation": op, "operationId": official_ops[op], "group": api_group(op.split(" ", 1)[1])}
            for op in sorted(official_ops, key=api_sort_key)
        ],
        "sites": payload_sites,
    }


def write_index(results_root: Path):
    """
    Write <results_root>/index.json listing every API version directory
    (v1, v2, ...) with its latest summary and dated history entries.
    Paths in the index are relative to results_root.
    """
    versions = {}
    for vdir in sorted(p for p in results_root.iterdir() if p.is_dir() and re.fullmatch(r"v\d+", p.name)):
        entry = {"latest": None, "history": []}
        latest = vdir / "latest"
        if (latest / "summary.json").exists():
            summary = parse_json(latest / "summary.json", {})
            entry["latest"] = {
                "summary": f"{vdir.name}/latest/summary.json",
                "report": f"{vdir.name}/latest/full-report.md",
                "generated_at": summary.get("generated_at", ""),
            }
        history = vdir / "history"
        if history.is_dir():
            for day in sorted((p for p in history.iterdir() if p.is_dir()), reverse=True):
                item = {"date": day.name}
                for name, key in (("summary.json", "summary"), ("full-report.md", "report")):
                    if (day / name).exists():
                        item[key] = f"{vdir.name}/history/{day.name}/{name}"
                entry["history"].append(item)
        versions[vdir.name] = entry

    index = {
        "schema_version": SUMMARY_SCHEMA_VERSION,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "versions": versions,
    }
    out = results_root / "index.json"
    out.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    print(f"Index written to {out}")


def main():
    """Main function to build the report."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--official-schema", help="Official OpenAPI spec file (required unless only --write-index)")
    parser.add_argument("--api-version", help="API version label (v1, v2). Default: taken from the official spec paths")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR),
                        help="Directory holding per-site results; reports are written here too")
    parser.add_argument("--write-index", metavar="RESULTS_ROOT",
                        help="Also rewrite RESULTS_ROOT/index.json (e.g. verification/test_results)")
    args = parser.parse_args()

    if not args.official_schema:
        if not args.write_index:
            parser.error("--official-schema is required unless only --write-index is given")
        write_index(Path(args.write_index))
        return

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    official_ops = load_official_operations(load_schema(args.official_schema))
    api_version = args.api_version or detect_api_version(official_ops)
    sites = sorted((load_site(d) for d in output_dir.iterdir() if d.is_dir()), key=site_sort_key)
    supported = [s for s in sites if s["supported"]]
    unsupported = [s for s in sites if not s["supported"]]

    all_local_ops = set()
    for site in sites:
        all_local_ops |= set(site["local"])

    lines = []

    def write(line=""):
        """Write a line to the report."""
        print(line)
        lines.append(line)

    now = datetime.now(timezone.utc)
    headers = ["operationId"] + [s["name"] for s in sites]

    def table(ops, cell):
        write("| " + " | ".join(headers) + " |")
        write("|" + "|".join(["---"] * len(headers)) + "|")
        for op in sorted(ops, key=api_sort_key):
            write("| " + " | ".join([op] + [badge(cell(s, op)) for s in sites]) + " |")

    write(f"# API Endpoints Report ({api_version})\n")
    write("> This report checks each facility's API against the official OpenAPI specification "
          "with automated schemathesis requests. It shows spec conformance only. It does not "
          "show whether a facility's service works for its users: an operation marked PARTIAL "
          "can be in daily production use.\n")
    write(f"**Generated at:** {now.strftime('%Y-%m-%d %H:%M UTC')}\n")
    write(f"**Official spec:** `{args.official_schema}`\n")
    write(f"**Sites tested:** {', '.join(s['name'] for s in supported) or 'none'}\n")
    if unsupported:
        write(f"**Sites without a {api_version} spec:** {', '.join(s['name'] for s in unsupported)}\n")
    write(f"**Official endpoints defined in spec:** {len(official_ops)}\n")
    levels = sorted({s["test_level"] for s in supported if s["test_level"]})
    if levels:
        write(f"**Schemathesis test level:** {', '.join(levels)}\n")
    write("")

    write("**Status meanings:**\n")
    write("- PASS: every check passed.")
    write("- PARTIAL: the operation answers, but some requests got 501 Not Implemented "
          "or responses that do not match the spec (for example an undocumented status code).")
    write("- NOT IMPLEMENTED: the operation is not in the facility's spec, or every request got 501 Not Implemented.")
    write("- FAIL: the operation never gave a non-5xx answer (server errors, timeouts or no response).")
    write("- SKIP: in the facility's spec but not tested. N/A: the facility has no spec for this API version.\n")

    write("## Spec Compliance (OperationId and API available at site from official spec)\n")
    table(official_ops, compliance_status)

    write("\n## Official Spec Schemathesis Test\n")
    table(official_ops, official_status)

    write("\n## Local Site Schemathesis Test\n")
    write(f"\n**Total endpoints discovered across local schemas:** {len(all_local_ops)}\n")
    table(all_local_ops, local_status)

    if unsupported:
        write(f"\n## Sites without a {api_version} spec\n")
        for site in unsupported:
            write(f"- **{site['name']}** ({site['base_url'] or site['host']}): {site['reason']}")

    write("\n---\n")
    write("<!-- Badge references -->")
    write("[badge-pass]: https://img.shields.io/badge/PASS-brightgreen")
    write("[badge-fail]: https://img.shields.io/badge/FAIL-red")
    write("[badge-skip]: https://img.shields.io/badge/SKIP-lightgrey")
    write("[badge-partial]: https://img.shields.io/badge/PARTIAL-yellow")
    write("[badge-not-implemented]: https://img.shields.io/badge/NOT%20IMPLEMENTED-lightgrey")
    write("[badge-extra]: https://img.shields.io/badge/EXTRA-orange")
    write("[badge-extra-pass]: https://img.shields.io/badge/EXTRA--PASS-blue")
    write("[badge-extra-fail]: https://img.shields.io/badge/EXTRA--FAIL-purple")
    write("[badge-unsupported]: https://img.shields.io/badge/N%2FA-lightgrey")

    report_file = output_dir / "full-report.md"
    report_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nReport written to {report_file}")

    summary = build_summary(api_version, args.official_schema, official_ops, sites, all_local_ops, now)
    summary_file = output_dir / "summary.json"
    summary_file.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Summary written to {summary_file}")

    if args.write_index:
        write_index(Path(args.write_index))


if __name__ == "__main__":
    main()
