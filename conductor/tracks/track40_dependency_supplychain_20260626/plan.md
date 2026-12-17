# Track 40: Dependency Automation & Supply Chain Security

**Dependencies**: Track 1
**Parallelization Node**: Infrastructure & Quality
**Status**: Planned

## Implementation Plan

| # | Task | Status | Owner |
|---|------|--------|-------|
| 1 | Create `.github/dependabot.yml` for pip, pixi, and GitHub Actions | [x] | conductor_orchestrator |
| 2 | Add `pip-audit` as pixi dev dependency | [x] | conductor_orchestrator |
| 3 | Add vulnerability scan step to CI workflow | [x] | conductor_orchestrator |
| 4 | Add `cyclonedx-bom` generation to CI or release workflow | [x] | conductor_orchestrator |
| 5 | Configure severity thresholds and failure policies | [x] | conductor_orchestrator |
| 6 | Test that Dependabot opens sample PR and CI scans correctly | [x] | conductor_orchestrator |
| 7 | Document dependency workflow in CONTRIBUTING.md | [x] | conductor_orchestrator |


## 2026-12-17: reproducible supported-runtime update (PR #339)

Preserve Python >=3.11. NetworkX 3.7 and Lingua 2.2 now require Python 3.12,
so the PEP 621 manifest selects NetworkX 3.6.1/Lingua 2.1.1 on Python 3.11 and
the newer lines on Python 3.12 and later. Keep Polars and CycloneDX within the
intended existing major lines. Select Semgrep >=1.189.0, which supports the
OpenTelemetry 1.45 line. Its schema requirement still needs jsonschema
`>=4.25.1,<4.26`, so defer the incompatible schema-minor update explicitly.

Native UV 0.13.15 on CPython 3.12.16 generated the committed 378-package lock;
`uv lock --check` passed. It resolves LanceDB 0.42.1, Polars 1.44.2,
CycloneDX BOM 7.6.0, Semgrep 1.189.0 and OpenTelemetry 1.45.3, with conditional
NetworkX/Lingua versions for the supported interpreters. The docs workflow now
selects Python 3.12 explicitly, avoiding the unsupported ambient runtime that
attempted to build lxml without system development headers.

A separate native export/audit of all extras reported 237 advisory records
across 21 dependency packages. This lock is reproducible but is not asserted
to pass the security gate. A targeted native update attempt for those packages
was killed under shared workspace memory pressure. Focused graph tests also
could not complete after the execution environment reset during dependency
provisioning; no component regression pass is claimed from that attempt.

The temporary draft-only resolver runs with `contents: read`, records the
exact source and tool versions, and retains a generated candidate plus its
audit JSON for review. Audit failures still fail the job; retaining an artifact
does not approve it. Review and commit a qualifying native candidate, remove
the temporary workflow, reconcile the supported production Pixi graph and run
the existing frozen-install, behavioral and audit gates before approval or
merge. No audit suppressions or scientific/quality gate reductions were added.


### Native audit repair candidate received — 17 December 2026

[Actions run 49934478653](https://github.com/edithatogo/nlp-policy-nz/actions/runs/49934478653)
resolved the targeted advisory packages with UV 0.13.15 on Python 3.12.16,
then passed `uv lock --python 3.12 --check` and exported all extras.
The source receipt is the exact reviewed head
`71d173de824a6d4458c130143c34ef522121d358`; its manifest digest matches.
The artifact archive SHA-256 is
`991360aa53a595a9b424558cf2aa8fb9ffc56e5dfd28c881967aa0e6b3cf43ac`,
and the native 385-package UV lock SHA-256 is
`8dd30bafbdc0161be01ccdde0517e87aca693c454774f72807792fa23a3cbc94`.
The generated lock is copied unchanged. The temporary resolver is removed
after retaining its source, toolchain, lock and audit evidence.

This candidate updates vulnerable dependency versions including aiohttp,
AnyIO, Datasets, dnspython, Filelock, Fsspec, GitPython, Msgpack, Pillow,
Pip, Pypdf, Soupsieve, Unstructured, urllib3 and Virtualenv. The all-extras
audit falls from 237 advisory records in 21 packages to 45 in five packages.
It still fails, and this draft must not be promoted on the solver result.
The remaining audited versions are MCP 1.29.0 (5 records), orjson 3.13.0
(4), setuptools 80.10.2 (3), vLLM 0.29.0 (32) and wcmatch 8.5.2 (1).
These counts are advisory records, not a claim about distinct CVEs or
production reachability.

Current upstream Semgrep 1.189.0 still pins MCP 1.29.0 and wcmatch ~=8.3.
The examined current vLLM 0.35.0 metadata requires MCP >=2.2,<3 and retains
a setuptools <81 bound on newer Python, so simply requesting the latest
vLLM cannot satisfy this combined graph. The orjson 3.13.0 audit entries
provide no fixed version. No dependency metadata, advisory suppressions,
security threshold or supported Python lane is changed to conceal these
constraints. Runtime/behavioral qualification and security remediation
remain outstanding, as does the production Pixi graph reconciliation.
