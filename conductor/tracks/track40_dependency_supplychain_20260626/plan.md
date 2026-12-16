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
