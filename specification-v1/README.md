![Department of Energy - Office of Science](images/doe-logo.jpg)

**IRI Facility Interface Design Document**
---

**I2SC-02**  
**Draft**  
**October 2025**

Editor: John MacAuley

Contributors: Ilya Baldin, Bjoern Enders, Carol Hawk, Gabor Torok, Justas Balcas, Addi Malviya Thakur, Paul Rich, Scott Campbell, Xi Yang, Thomas Uram, Tyler J. Skluzacek

# OpenAPI specification for the Facility API suite **[openapi/](./openapi/)**

OpenAPI 3.1 was chosen for documentation of the REST API because it is fully compatible with JSON Schema 2020-12, 
which improves interoperability and validation in tooling. ([OpenAPI Initiative Publications][1])

Here are the maintained OpenAPI definitions for the IRI Facility API:
- all_spec_v1.yaml **[YAML](./openapi/all_spec_v1.yaml)** - official v1 artifact built from the `iri-facility-api-python` `1.1.0` implementation line
- all_spec.yaml **[YAML](./openapi/all_spec.yaml)** - combined lifecycle artifact for the top-level modular tree

The v2 specification lives in its own directory: **[IRI Specification 2.0](../specification-v2/README.md)**.

The NERSC draft OpenAPI definitions for job submission and filesystem operations were removed from this tree; the last revision is kept in Git history:
- nersc-openapi-job-draft.json **[JSON](https://github.com/doe-iri/iri-facility-api-docs/blob/e9991416f1f5a6622b383bacf6e2dae16cafcb69/specification/openapi/nersc-openapi-job-draft.json)**

# Design Documentation

 - **[1. Introduction](./introduction.md)**
 - **[2. User Stories](./user-stories.md)**
 - **[3. User Requirements](./requirements.md)**
 - **[4. Design Requirements](design-requirements.md)**
 - **[5. Implementation Requirements](implementation-requirements.md)**
 - **[6. Conceptual Model](./conceptual-model.md)**
     - **[6.1 NamedObject](./conceptual-model.md#61-namedobject)**
     - **[6.2 Facility Model](./conceptual-model.md#62-facility-model)**
       - **[6.2.1 Facility](./conceptual-model.md#621-facility)**
       - **[6.2.2 Resource](./conceptual-model.md#622-resource)**
       - **[6.2.3 Site](./conceptual-model.md#623-site)**
       - **[6.2.4 Location](./conceptual-model.md#624-location)**
       - **[6.2.5 Relationships](./conceptual-model.md#625-relationships)**
     - **[6.3 Status Model](./conceptual-model.md#63-status-model)**
       - **[6.3.1 Incident](./conceptual-model.md#631-incident)**
       - **[6.3.2 Event](./conceptual-model.md#632-event)**
       - **[6.3.3 Resource](./conceptual-model.md#633-resource)**
       - **[6.3.4 Relationships](./conceptual-model.md#634-relationships)**
     - **[6.4 Allocation Model](./conceptual-model.md#64-allocation-model)**
       - **[6.4.1 Project](./conceptual-model.md#641-project)**
       - **[6.4.2 ProjectAllocation](./conceptual-model.md#642-projectallocation)**
       - **[6.4.3 UserAllocation](./conceptual-model.md#643-userallocation)**
       - **[6.4.4 Capability](./conceptual-model.md#644-capability)**
       - **[6.4.5 Resource](./conceptual-model.md#645-resource)**
       - **[6.4.6 Relationships](./conceptual-model.md#646-relationships)**
     - **[6.5 Job Model](./conceptual-model.md#65-job-model)**
       - **[6.5.1 Job](./conceptual-model.md#651-job)**
       - **[6.5.2 JobStatus](./conceptual-model.md#652-jobstatus)**
       - **[6.5.3 JobSpec](./conceptual-model.md#653-jobspec)**
       - **[6.5.4 ResourceSpec](./conceptual-model.md#654-resourcespec)**
       - **[6.5.5 JobAttributes](./conceptual-model.md#655-jobattributes)**
       - **[6.5.6 JobStateType](./conceptual-model.md#656-enum-jobstatetype)**
       - **[6.5.7 Relationships](./conceptual-model.md#657-relationships)**
     - **[6.6 Relationships](./conceptual-model.md#66-relationships)**
 - **[7. New API requests](./new-api-requests.md)**


# REST API Specification

## 7. Facility Model
  - ### 7.1 Facility **[facility-facility.md](./facility-facility.md)**
  - ### 7.2 Sites **[conceptual-model.md#623-site](./conceptual-model.md#623-site)**
  - ### 7.3 Locations **[conceptual-model.md#624-location](./conceptual-model.md#624-location)**
  - ### 7.4 Resources **[status-resources.md](./status-resources.md)**
## 8. Status Model
   - ### 8.1 Events **[status-events.md](./status-events.md)**
   - ### 8.2 Incidents **[status-incidents.md](./status-incidents.md)**
## 9. Allocation Models **[conceptual-model.md#64-allocation-model](./conceptual-model.md#64-allocation-model)**
   - ### 9.1 Project **[conceptual-model.md#641-project](./conceptual-model.md#641-project)**
## 10. Job Model
  - ### **[10.1 DRAFT: Job](./job-job.md)**
## 11. Filesystem Model
  - ### **[11.1 DRAFT: Filesystem](./filesystem-filesystem.md)**

# Supporting Materials

## Images used within the document [images/](./images/)

Directory containing supporting images:
- `doe-logo.jpg` - DOE logo (JPEG format)
- `doe-logo.png` - DOE logo (PNG format)
- `facility-status-model.png` - Facility and Status Model diagram

## Standards Referenced

The specification references and adheres to the following standards:
- OpenAPI 3.1.0 (alignment with JSON Schema 2020-12)
- JSON Schema 2020-12
- RFC 9457 - Problem Details for HTTP APIs
- RFC 9110 - HTTP Semantics
- RFC 8288 - Web Linking
- RFC 6750 - OAuth 2.0 Bearer Token Usage
- ISO 8601 - Date and time format

---

*Last Updated: October 24, 2025*
