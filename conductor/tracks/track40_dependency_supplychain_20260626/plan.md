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


## 2026-12-17: compatible major-update repair (PR #341)

Select Astro 7.5.2, MDX 8.2.0 and Starlight 0.43.3 together. The existing
Starlight content loader already uses the supported API. Astro's current
checker declares TypeScript 5/6 peers, so retain TypeScript 6.0.3; the compiler
7 migration is deferred until the checker supports it. Regenerated
`docs-site/package-lock.json` with native npm without peer-check bypasses.
The docs workflow now uses a frozen npm install and explicitly selects supported
Python 3.12 for reference generation. `npm ci`, `npm run docs:check`
(zero errors/warnings/hints), and
`npm run docs:build` (23 pages and the Pagefind index) passed on Node 24.24.0.

Mutatest 3.1.0 requires coverage <6, while pytest-cov 7 requires coverage
>=7.10.6. Keep pytest-cov on its compatible 5.x line in both manifests until
the mutation runner is migrated. Native UV 0.13.15 generated `uv.lock`;
`uv lock --check` passed. Installed the selected pytest 9.1.1, pytest-cov 5.0.0,
coverage 5.5 and mutatest 3.1.0 combination on CPython 3.12.16. The existing
archive regression/serialization suite passed all 15 tests with 94.41%
combined coverage against the retained 90% floor. The existing fail-closed
four-mutant fixed-seed archive gate passed in a subsequent separate run.
Corrected its launcher regression to compare the actual `sys.executable`;
the previous `python.exe` suffix assertion incorrectly rejected Linux.

These checks qualify the repaired docs graph and the selected bounded Python
tooling surface. They do not qualify every proposed runtime-major update.
The changed Pixi manifest still requires a native generated lock for all
supported environments/platforms, followed by the existing production
regressions and dependency-audit gates. This PR remains draft until those
requirements and applicable current-head GitHub Actions pass.


### Base integration

Integrated master `c7635be4019f938769a345ec446d2352bc3e37f0`, including the
fast-uri 3.1.7 remediation. Resolved the generated npm-lock conflict by deleting
only the conflicted artifact and rerunning native npm resolution. All 462
package entries retain the same resolved versions, URLs and integrity digests
as the locally validated graph; fast-uri is 3.1.9. No dependency floor or
validation gate was lowered to resolve the conflict.
