# Plan: Track 104 CI tiering & publish honesty

Track issue: [#201](https://github.com/edithatogo/nlp-policy-nz/issues/201)

## Public privacy maintenance, 26 December 2026

- [~] Verify the shared privacy pin and the complete local history. Retain
  the weekly schedule, merge queue, repository profile and Ubuntu runner.
- [~] The #426 push check was cancelled. The separate
  [full check](https://github.com/edithatogo/nlp-policy-nz/actions/runs/51951430923)
  passed on 27148e3. Keep publication, self-heal approval and data access
  settings unchanged. Verify later revisions independently.
- [~] Restore the docs check after [run 51934089279](https://github.com/edithatogo/nlp-policy-nz/actions/runs/51934089279).
  Use Python 3.15.3 with a separate pinned set of reference imports. The site
  stays on TypeScript 6.0.3 because the Astro checker requires version 5 or 6.
  A clean install, strict extraction of 18 paths, the adoption claims check
  and all 23 pages passed locally. Verify the hosted build separately.
  The [hosted build](https://github.com/edithatogo/nlp-policy-nz/actions/runs/51951388844)
  passed on 27148e3. Reference imports do not qualify the runtime or a benchmark.
- [~] Restore the explicit Pixi install after
  [the #428 setup failure](https://github.com/edithatogo/nlp-policy-nz/actions/runs/51964996327).
  Both benchmark jobs must disable the setup action cache when they defer
  installation to the frozen py312 command. The regression failed before
  the fix. All 13 Track 104 and commit policy tests passed on Python 3.15.3.
  Verify hosted benchmark execution separately. This change does not
  refresh the baseline or change publication or write permissions.

## Phase 0: PR fast lane ([#216](https://github.com/edithatogo/nlp-policy-nz/issues/216))

- [ ] Task: Red — workflow contract tests / documented matrix assertions
- [ ] Task: Green — split `ci.yml` (or add workflow) for PR fast vs full matrix
- [ ] Task: Keep SAST/SBOM on Ubuntu 3.12 PR path
- [ ] Task: Phase Verification & Checkpoint (Refer to workflow.md)

## Phase 1: Publish honesty ([#217](https://github.com/edithatogo/nlp-policy-nz/issues/217))

- [ ] Task: Document HF/Zenodo/PyPI/OSF sandbox vs production gates
- [ ] Task: Cross-link Track 45/release workflows; no false hosted claims
- [ ] Task: Phase Verification & Checkpoint (Refer to workflow.md)

## Phase 2: Self-heal & experimental policy ([#218](https://github.com/edithatogo/nlp-policy-nz/issues/218))

- [ ] Task: Require label/approval for self-heal merge path
- [ ] Task: Move Mojo/experimental off PR critical path
- [ ] Task: Note Dependabot vs Renovate policy
- [ ] Task: Phase Verification & Checkpoint (Refer to workflow.md)
