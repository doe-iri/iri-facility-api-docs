#!/usr/bin/env python3
"""
Run the full API validation suite for IRI facilities against one API version.

Outputs per-site artifacts into: <output-dir>/<hostname>/
Every site gets a site.json that records whether it publishes a spec for the
requested version. Sites without one are marked unsupported and not tested.
"""

import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

DEFAULT_OUTPUT_DIR = Path(__file__).parent / "output"
FETCH_TIMEOUT = 30
# api-validator.py options per test level. Requests for one run of the 48
# operation v2 spec against the reference implementation, 2026-12-17:
# quick 288, standard 892, full 3114. The coverage phase (boundary and
# invalid values for every parameter) is most of the difference.
TEST_LEVELS = {
    "quick": ["--phases", "examples,fuzzing", "--max-examples", "5"],
    "standard": ["--phases", "examples,coverage,fuzzing", "--generation-mode", "positive", "--max-examples", "5"],
    "full": ["--phases", "examples,coverage,fuzzing", "--max-examples", "20"],
}


def hostname_from_url(url: str) -> str:
    """ Convert a URL to a filesystem-friendly hostname string. """
    return urlparse(url).netloc.replace(":", "_")


def run_cmd(cmd, cwd=None):
    """ Run a command and print it. """
    print(" ".join(cmd))
    subprocess.run(cmd, check=False, cwd=cwd)


def spec_candidates(site: str, api_version: str, extra_paths):
    """Return the spec URLs to try for api_version, most specific first."""
    root = site.rstrip("/")
    paths = list(extra_paths or []) + [f"/api/{api_version}/openapi.json", "/openapi.json"]
    seen = []
    for path in paths:
        url = root + "/" + path.lstrip("/")
        if url not in seen:
            seen.append(url)
    return seen


def fetch_json(url: str):
    """GET url anonymously; return (http_status, parsed_json_or_None, problem)."""
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=FETCH_TIMEOUT) as resp:
            body = resp.read()
            status = resp.status
    except urllib.error.HTTPError as exc:
        return exc.code, None, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return 0, None, f"unreachable: {getattr(exc, 'reason', exc)}"
    try:
        return status, json.loads(body), ""
    except ValueError:
        return status, None, "response is not JSON"


def discover_spec(site: str, api_version: str, extra_paths=None):
    """
    Find the site's OpenAPI document for api_version.

    A document counts only if it defines operations under /api/<api_version>/,
    so a v1 spec served at /openapi.json is not mistaken for v2 (and the other
    way round). Returns a dict for site.json.
    """
    prefix = f"/api/{api_version}/"
    attempts = []
    for url in spec_candidates(site, api_version, extra_paths):
        status, doc, problem = fetch_json(url)
        if doc is not None and not problem:
            paths = doc.get("paths") if isinstance(doc, dict) else None
            if isinstance(paths, dict) and any(p.startswith(prefix) for p in paths):
                attempts.append({"url": url, "status": status, "result": "ok"})
                return {
                    "supported": True,
                    "spec_url": url,
                    "spec_version": str((doc.get("info") or {}).get("version", "")),
                    "reason": "",
                    "attempts": attempts,
                }
            problem = f"no operations under {prefix}"
        attempts.append({"url": url, "status": status, "result": problem})
    reasons = "; ".join(f"{a['url']}: {a['result']}" for a in attempts)
    return {
        "supported": False,
        "spec_url": "",
        "spec_version": "",
        "reason": f"no {api_version} OpenAPI spec found ({reasons})",
        "attempts": attempts,
    }


def run_for_site(site, name, api_version, official_schema, validator_script, output_dir, extra_paths,
                 rate_limit, test_level):
    """ Run all validation steps for a single site. """
    host = hostname_from_url(site)
    site_dir = output_dir / host
    site_dir.mkdir(parents=True, exist_ok=True)

    discovery = discover_spec(site, api_version, extra_paths)
    meta = {
        "name": name or host,
        "host": host,
        "base_url": site,
        "api_version": api_version,
        "official_schema": official_schema,
        "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "test_level": test_level,
        "rate_limit": rate_limit or "",
        **discovery,
    }
    (site_dir / "site.json").write_text(json.dumps(meta, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    if not discovery["supported"]:
        print(f"SKIP {site}: {discovery['reason']}")
        return
    spec_url = discovery["spec_url"]
    print(f"Using {api_version} spec {spec_url}")
    limit = (["--rate-limit", rate_limit] if rate_limit else []) + TEST_LEVELS[test_level]

    # 1. Spec compliance
    run_cmd([
        sys.executable, str(validator_script),
        "--baseurl", site,
        "--checkspeccompliance",
        "--official-schema", official_schema,
        "--facility-schema-url", spec_url,
        "--report-name", str(site_dir / "spec"),
        "--compliance-json", str(site_dir / "spec.compliance.json")
    ])

    # 2. Local schema validation
    run_cmd([
        sys.executable, str(validator_script),
        "--baseurl", site,
        "--schema-url", spec_url,
        "--report-name", str(site_dir / "local"),
        "--responses-json", str(site_dir / "local.responses.json"),
        *limit,
    ])

    # 3. Official schema validation; operations missing from the site's spec are skipped
    run_cmd([
        sys.executable, str(validator_script),
        "--baseurl", site,
        "--schema-path", official_schema,
        "--facility-schema-url", spec_url,
        "--report-name", str(site_dir / "official"),
        "--responses-json", str(site_dir / "official.responses.json"),
        *limit,
    ])


def main():
    """ Main entry point for the site validation script. """
    parser = argparse.ArgumentParser()
    parser.add_argument("--official-schema", required=True)
    parser.add_argument("--sites", nargs="+", required=True)
    parser.add_argument("--api-version", default="v1",
                        help="API version to validate (v1, v2, ...). Default: v1")
    parser.add_argument("--name", help="Display name for the site (only with a single --sites URL)")
    parser.add_argument("--spec-path", action="append",
                        help="Extra spec path to try before the defaults /api/<version>/openapi.json "
                             "and /openapi.json. May be repeated.")
    parser.add_argument("--rate-limit",
                        help="Maximum request rate for the schemathesis runs, e.g. 10/s. Default: no limit")
    parser.add_argument("--test-level", choices=sorted(TEST_LEVELS), default="quick",
                        help="How many schemathesis cases to send: quick (examples and 5 random cases per "
                             "operation), standard (adds valid boundary values), full (adds invalid values, "
                             "20 random cases). Default: quick")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR),
                        help="Directory for per-site results. Default: verification/output")

    parser.add_argument(
        "--validator-script",
        default=Path(__file__).parent / "api-validator.py",
        help="Path to api-validator.py (default: same directory as this script)"
    )

    args = parser.parse_args()

    if not re.fullmatch(r"v\d+", args.api_version):
        parser.error(f"--api-version must look like v1 or v2, got {args.api_version!r}")
    if args.rate_limit and not re.fullmatch(r"[1-9][0-9]{0,5}/[smhd]", args.rate_limit):
        parser.error(f"--rate-limit must look like 10/s or 300/m, got {args.rate_limit!r}")
    if args.name and len(args.sites) != 1:
        parser.error("--name can only be used with a single --sites URL")

    validator_script = Path(args.validator_script).resolve()

    if not validator_script.exists():
        print(f"ERROR: validator script not found: {validator_script}")
        sys.exit(1)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for site in args.sites:
        print(f"\n=== Running {args.api_version} validation for {site} "
              f"(test level {args.test_level}, rate limit {args.rate_limit or 'none'}) ===")
        run_for_site(site, args.name, args.api_version, args.official_schema,
                     validator_script, output_dir, args.spec_path, args.rate_limit, args.test_level)


if __name__ == "__main__":
    main()
