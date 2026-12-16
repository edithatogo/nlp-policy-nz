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

## PR #338 dependency repair — 17 December 2026

Reviewed source: `13bba44741031006920e6998b7f9a818e4c94728`.
The manifest raises package floors but leaves the committed Pixi resolution
stale. The first native Pixi 0.87.0 solve rejected the macOS ARM64 target:
Torch >=2.14.1 has no wheel compatible with the default macOS 13 target.
The official PyPI 2.14.1 metadata includes Python 3.11/3.12 ARM64 wheels
marked `macosx_14_0_arm64`, so the manifest now declares macOS 14 explicitly
and the README describes the requirement. Python 3.11 compatibility and
Python 3.12 production lanes remain in the manifest.

The two application Docker stages retain Python 3.13, matching the existing
container contract. The separate cloud OCR image is unaffected.

Two further native resolution attempts were terminated with exit 137 during
shared workspace memory/disk exhaustion, including a single Linux/py312
solve. No generated lock from those incomplete attempts is published. An
isolated read-only draft Actions job uses pinned Pixi 0.87.0 and records the
exact source, toolchain and manifest/lock hashes. It resolves all declared
environments/platforms and uploads the generated lock only after success.
It has no repository write permission and leaves the normal frozen installs,
dependency audits, supported-platform checks and container gates intact.

The PR remains draft until the generated lock is inspected and committed,
the temporary resolution workflow is removed, and applicable current-head
Actions pass. No successful security audit or runtime acceptance is claimed
from the structural preparation or incomplete local solves.

Validation of the Docker correction: the four existing Track38 container
contract tests passed with CPython3.15.2, and `git diff --check` passed. These
are source-contract tests; a built container and supported runtime execution
are separate required hosted checks. The initial isolated test environment
needed requests installed before collection could run.
