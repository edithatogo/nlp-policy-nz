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


### 2026-12-17: runtime-qualified resolver follow-up

A native Pixi 0.87.0 resolution with the explicit macOS 14 floor reached the
Python 3.11 graph and rejected NetworkX 3.7, whose package metadata requires
Python 3.12 or later. Keep the common floor at NetworkX 3.6.1 and select 3.7
through the Python 3.12, 3.13 and 3.14 features. The Python 3.11 compatibility
lane is retained.

Semgrep 1.189.0 supports the proposed OpenTelemetry 1.45 line but still requires
jsonschema `~=4.25.1`. Keep jsonschema on `>=4.25.1,<4.26` and raise the scanner
floor to 1.189.0. The grouped jsonschema 4.26 update is deferred while this
upstream constraint remains; the schema-validation and security-scan gates
remain enabled.

The following native resolution advanced to the experimental Python 3.13
macOS source-dependency metadata step. `--no-install` prevents Pixi from
provisioning the Conda interpreter needed to inspect that metadata, so the
read-only draft resolver may now provision its own environment. Repository
permissions remain `contents: read`; only a successfully generated lock and
its tool/source receipts are uploaded. Repeated local diagnostic attempts
were terminated with exit 137 under shared workspace memory pressure.

No generated Pixi lock is claimed yet. The PR stays draft pending successful
native lock generation, review of its resolved versions, and the existing
frozen-install, regression, audit and platform gates. Remove the temporary
resolver workflow after committing the qualified generated artifact.


### Current base integration

Integrated master `c7635be4019f938769a345ec446d2352bc3e37f0`, preserving its
fast-uri 3.1.7 remediation. The merge had no conflicts. Native npm
`install --package-lock-only --ignore-scripts --no-audit --no-fund` passed
on the resulting docs manifest/lock; its only resolution change relative to
the previous PR head is the base branch's fast-uri 3.1.5 to 3.1.7 update.
The production Pixi candidate still requires the hosted native resolver and
all existing validation gates before this draft is ready.


### Native all-platform resolution received — 17 December 2026

The read-only resolver completed successfully on exact source
`ade20877478623da4ca5254f3dba9d2a5d534111` in
[Actions run 49934843855](https://github.com/edithatogo/nlp-policy-nz/actions/runs/49934843855).
It used Pixi 0.87.0 and resolved all eleven declared environments across
Linux, Windows and the declared macOS 14 ARM64 target. The downloaded
artifact archive matched SHA-256
`bdbdc3ff8c78331f5bb0e96b004201b258ca4d9ec2cd6be188addbbbc9bf13e2`.
Its source receipt and manifest SHA-256 match this PR before publication.
The native generated lock is committed unchanged, SHA-256
`da86a856d945abbcc0f4b67c350877d7fc035adc67a541e33d8c0b1b69b94a97`.
The temporary resolver workflow has been removed.

The graph retains NetworkX 3.6.1 for Python 3.11, selects 3.7 for the newer
Python features, and respects Semgrep 1.189.0/jsonschema 4.25.1 compatibility.
The Mutatest dependency still selects pytest-cov 5.0.0 and coverage 5.5.
The existing open-ended floors also resolve Polars 2.2.0, pypdf 7.4.0,
Torch 2.15.0 and Unstructured 0.27.39. These are explicitly part of the
new graph to qualify; successful resolution is not API compatibility or
scientific/runtime acceptance. The native resolver reduced the aggregate
package records from 992 to 832; no lock record was edited by hand.

The draft remains in progress. Full frozen installs, regression tests,
security audits, container execution and platform Actions must qualify
the resulting commit before merge. No security or runtime pass is inferred
from the successful solver or archive-integrity checks.
