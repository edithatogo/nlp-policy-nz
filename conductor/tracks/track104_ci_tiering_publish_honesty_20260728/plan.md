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

- [~] Restore the [documented Python lanes](../../../docs/python-runtime-matrix.md)
  after [CI](https://github.com/edithatogo/nlp-policy-nz/actions/runs/51964996403)
  and [container smoke](https://github.com/edithatogo/nlp-policy-nz/actions/runs/51964996452)
  failed on #428. Both named environments resolved Python 3.15 and omitted
  spaCy. The Windows lane also attempted a NumPy source build.
  Check the manifest, all locked platforms, actual CI interpreter and
  Renovate grouping. Retain the isolated tools introduced by #427.
  The initial local checks failed on the Python range, ML layout and
  mutation tool location on both 3.11.18 and 3.12.16.
  The [scheduled Conductor job](https://github.com/edithatogo/nlp-policy-nz/actions/runs/51975246592)
  also rejected the stale lock before track processing. Require a lock check
  before frozen CI installs. Check all 13 Pixi environments across three
  platforms. Reconcile optional uv groups without reversing #424. Verify
  the [runtime boundaries](../../../docs/python-runtime-matrix.md#separate-tool-environments)
  and require a separate hosted result. Keep the research and release gates intact.
- [~] Reconcile the Node 24 pins adopted by #393 and #394. The old pin
  contract rejected 45 references. Use the same upload action across all
  callers, retain full commit pins and require all three actions to be present.
  Preserve existing triggers, permissions and publication conditions.
- [~] Reconcile [PR 429](https://github.com/edithatogo/nlp-policy-nz/pull/429).
  Retain the lazy tokenizer exports and both isolated smoke tests. The
  received lock passed all 15 archive tests, but the launcher could not
  import setuptools. Check launcher help separately. With setuptools in
  the locked mutation profile both checks passed on Linux with Python
  3.12.16. Importing the language guard left spaCy unloaded. Changes to
  the previous proposal's lock selections affect only the two isolated
  profiles. Hosted CI and a mutation run remain separate gates.

- [~] Reconcile [PR 430](https://github.com/edithatogo/nlp-policy-nz/pull/430)
  with the locked Python profiles. The documentation job checks the interpreter
  against the reference wheels. The container must install the checkout after
  resolving the environment. In a clean Python 3.12.16 environment with only
  the locked application and build dependencies, the health check failed
  and the CLI was missing. Installing the wheel offline fixed both checks.
  After #430 landed, the receiving project failed `uv lock --check`.
  The revised lock preserves the 384 packages in the tested proposal
  and adds three packages for the build. The ARM64 preview selected
  138 compatible wheels. Buildx checked both platform definitions.
  The 54 focused tests passed. All 33 isolated configuration changes
  were rejected and passed on reversal. Both native image builds and
  the receiving CI checks remain open. Keep publication on hold.

## Receiving checks for PR 436, 28 December 2026

- [~] Use the reviewed [shared installer](https://github.com/edithatogo/repository-standards/pull/735)
  at `7da6e0cf383c478b38edacea404e1a41afe4710d`.
  Project constraints had interrupted setup before the check. The isolated
  installer passed in this project with uv 0.13.10. Keep full history and
  the existing profile. Verify the hosted result on this revision.
- [~] Use the base image's pip to target the selected interpreter. The
  locked Pixi environment has no pip module. The offline install passed
  with its build tools, and both the package metadata and launcher used
  the intended Python 3.12 environment. Eleven focused CI and container
  tests passed. Keep both hosted image builds and publication gates intact.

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
