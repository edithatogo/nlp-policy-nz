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

## Dependency-provider reconciliation — 7 December 2026

- [~] Correct Renovate's unsupported notification option (#356). Validate the exact configuration with Renovate and run ordinary repository checks before merge.
- [ ] Review branch-automerge, shared preset/manager coverage, publication and mirror side effects before activating the repaired config. Establish actual hosted Renovate first-run evidence; only then reconcile competing Dependabot configuration and existing PRs with edithatogo/repository-standards#2.

The historical tasks above are not rewritten as migration acceptance. Master push selects publication/mirror workflows, so the repair is a draft candidate only; no merge, deployment, mirror sync or provider activation is accepted.
