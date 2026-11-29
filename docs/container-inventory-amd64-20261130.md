# Runtime amd64 inventory evidence — 30 November 2026

## Decision and scope

This receipt records the bounded inventory investigation for existing draft
[PR #369](https://github.com/edithatogo/nlp-policy-nz/pull/369). All ten unresolved
entries can be associated with exact files in authoritative package archives.
The inspected evidence does **not** establish ten truthful component versions.
The original inventory and its ten `UNKNOWN` versions remain unchanged, and the
inventory failure remains a blocker. This is a provenance handoff, not a successful
Grype scan or an authorization to release.

The observation was made on 30 November 2026 in Australia/Brisbane
(29 November UTC). The relevant source identities are:

| Item | Exact identity |
| --- | --- |
| Existing PR head inspected before this documentation update | `069010cd14a78298e6da398f4f3f2ac5138eb507` |
| Existing owned branch | `security/grype-container-gates-20261120` |
| Receiving `master` at inspection | `c7635be4019f938769a345ec446d2352bc3e37f0` |
| Retained build source, a synthetic PR merge | `b7a6268dc23b4599215305653beb532090d418f4` |
| Shared tree of that PR head and synthetic merge | `e743fff83e6fc03094ef279d83483e9455bcfa6f` |
| `pixi.lock` SHA-256 in that tree | `3a22286f6fb3cf60565f8e9c67d1ebc08ceb5de84152a1a229ba17868e9cce86` |
| Shared scanner pin | `bc76f1fbe0fa87a1371eadc06b08f54b48c623f7` |

The synthetic merge has parents `c7635be4019f938769a345ec446d2352bc3e37f0`
and `069010cd14a78298e6da398f4f3f2ac5138eb507`, in that order. Its tree equality
binds the inspected lockfile to the retained build source. The receipt does not
represent a build of the later documentation commit or evidence from receiving
`master` after merge. This PR remains unmerged.

## Retained build and scanner input

Source: [run 44609574516, runtime amd64 job 135862253951](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574516/job/135862253951).

| Retained evidence | SHA-256 |
| --- | --- |
| [Input artifact 14574082963](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574516/artifacts/14574082963), `container-input-runtime-amd64`, 480,649 bytes | `22c25d234a4633fc9c96a80c7d89af169877e98f3c073de86afb00e29dee98c0` |
| [Error artifact 14573129873](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574516/artifacts/14573129873), `grype-pr-runtime-amd64`, 475,353 bytes | `dd0daf8fed41a42f5bbd7c5e9a23cfbfde534885e71fa9f3126eb999fcd66917` |
| Input `sbom.cdx.json`, byte-identical to error artifact `input.sbom.json` | `e7687e572536c1d65e6fcdd3e34db7c79ec0311a89bfc89e75bf5e2a81d62585` |
| OCI index | `01a70d947a8512bed4c2518b9da2ebc0313afb6e3afc982e1e7d25fea4ee863c` |
| OCI manifest and recorded Buildx output digest | `98f94ac0e12253615b8c934e1c9ef737e67b01d515d2260f3fc94c745e55974c` |
| OCI configuration | `751fb29a247d0cc192e5dfedec50ab93dcae68cf5e082b6f54f060c7a8436519` |

Downloaded artifact digests match GitHub's artifact metadata. Retained index,
manifest and configuration hashes were checked, including the manifest-to-config
link and `linux/amd64` platform. The archive retains OCI metadata, blob checksums
and SBOM, **not the full filesystem layers**. File identity below therefore relies
on the retained Syft file-component hashes; it is not a new extraction of the image.

The job log and step results show that the local OCI build, OCI byte binding,
Syft 1.57.2 cataloguing and SBOM hash binding completed. The Python scanner wrapper
then failed inventory preflight with `inventory contains unresolved package versions`.
Its retained `policy.json` says `outcome: error`, `mode: advisory`,
`severity_cutoff: critical`, and identifies the exact SBOM and build source above.
The wrapper started at `2026-11-19T21:05:02.553091+00:00` and finished at
`2026-11-19T21:05:02.588024+00:00`. Grype engine/database matching did not run for
this runtime input; no vulnerability count or clean runtime baseline follows.

There are **855 non-file components**, including **ten `UNKNOWN` entries**, and
**4,134 file components**. Each unknown package's `syft:location:0:path` was joined
to the separate file component whose `name` is that path. Every matching SHA-256
was compared with the authoritative archive member and its package file record.
All ten locations have layer diff ID
`sha256:6cfc5abd4fe6572346b948f378488416037ec7d7d6a42c2e6bd68bfef66f6fae`,
which is present in the retained configuration's `rootfs.diff_ids`. This is an
uncompressed layer identity, not a claim that its layer bytes were re-downloaded.

## Exact file identities

All image paths below have prefix
`/app/.pixi/envs/py312/lib/python3.12/site-packages/`.

| Unresolved component | Path below prefix | File SHA-256 |
| --- | --- | --- |
| `cli` | `setuptools/cli.exe` | `32acc1bc543116cbe2cff10cb867772df2f254ff2634c870aef0b46c4b696fdb` |
| `cli-32` | `setuptools/cli-32.exe` | `32acc1bc543116cbe2cff10cb867772df2f254ff2634c870aef0b46c4b696fdb` |
| `cli-64` | `setuptools/cli-64.exe` | `bbb3de5707629e6a60a0c238cd477b28f07f0066982fda953fa6fcec39073a4a` |
| `cli-arm64` | `setuptools/cli-arm64.exe` | `b9a7d08da880dfac8bcf548eba4b06fb59b6f09b17d33148a0f6618328926c61` |
| `gui` | `setuptools/gui.exe` | `85dae1e95d77845f2cb59bcac3d4afe74bbe4c91a9bcc5bf4a71cd43104dbe7c` |
| `gui-32` | `setuptools/gui-32.exe` | `85dae1e95d77845f2cb59bcac3d4afe74bbe4c91a9bcc5bf4a71cd43104dbe7c` |
| `gui-64` | `setuptools/gui-64.exe` | `3471b6140eadc6412277dbbefe3fef8c345a0f1a59776086b80a3618c3a83e3b` |
| `gui-arm64` | `setuptools/gui-arm64.exe` | `e694f4743405c8b5926ff457db6fe7f1a12dec7c16a9c3864784d3f4e07ae097` |
| `gradio-server-app` | `gradio/templates/node/build/package.json` | `199463888019bb264b814e16c2e442aeeea1e6fcff12338044155ef5732c62da` |
| `github.com/wandb/wandb/core` | `wandb/bin/wandb-core` | `9316a13eea6e70650f4c8552ef0e4568cc2f515a2acf4db00555fae8bd196e10` |

The names `cli-arm64` and `gui-arm64` refer to bundled Windows PE files inside
the retained **amd64** image. This investigation did not take up the runtime arm64
build. Eight launcher entries have six distinct hashes; all eight entries remain.

| Component | Original package `bom-ref` | Separate file `bom-ref` |
| --- | --- | --- |
| `cli` | `7bbdb8b2ea9ce8c9` | `0d2c44c8d8e9a196` |
| `cli-32` | `17a4631c0904ef76` | `68b4897746353332` |
| `cli-64` | `7f43e1c7bf92318d` | `fb40d779461c2a01` |
| `cli-arm64` | `58b288326059c522` | `bae2d39bcddcbead` |
| `gui` | `f27b5758852ba98c` | `89e2286cc45492e5` |
| `gui-32` | `ac228b96a9f1ecc7` | `34d85b2d1e1b991a` |
| `gui-64` | `4429e07bfe731b6e` | `71baf4c1be54a6c5` |
| `gui-arm64` | `6adcb85659a1498b` | `042ffa3da8720ad3` |
| `gradio-server-app` | `pkg:npm/gradio-server-app?package-id=8e6057a05683154f` | `a91b62bb8a8bc540` |
| `github.com/wandb/wandb/core` | `pkg:golang/github.com/wandb/wandb/core?package-id=869a7e77cf64d6ff` | `15520724b44ab804` |

## Authoritative package bindings and remaining proof

### Setuptools launchers: eight entries

The exact locked Conda package is
[`setuptools-82.0.1-pyh332efcf_0.conda`](https://conda.anaconda.org/conda-forge/noarch/setuptools-82.0.1-pyh332efcf_0.conda),
639,697 bytes, SHA-256
`82088a6e4daa33329a30bc26dc19a98c7c1d3f05c0f73ce9845d4eab4924e9e1`.
All eight launcher member hashes and sizes match `info/paths.json` and the retained
SBOM. Installed `PKG-INFO` and `top_level.txt` hashes also match that package.

The same bytes appear in the official [PyPI 82.0.1 archives](https://pypi.org/pypi/setuptools/82.0.1/json):

| Archive | SHA-256 |
| --- | --- |
| `setuptools-82.0.1-py3-none-any.whl` | `a59e362652f08dcd477c78bb6e7bd9d80a7995bc73ce773050228a348ce2e5bb` |
| `setuptools-82.0.1.tar.gz` | `7d872682c5d01cfde07da7bccc7b65469d3dca203318515ada1de5eda35efbf9` |

Wheel `RECORD` hashes/sizes agree. The [Conda feedstock recipe](https://github.com/conda-forge/setuptools-feedstock/blob/f5d57673366c72887df498499e979b688f5eb6aa/recipe/meta.yaml)
pins that sdist. Tag `v82.0.1` resolves to upstream commit
[`5a13876673a41e3cd21d4d6e587f53d0fb4fd8e5`](https://github.com/pypa/setuptools/tree/5a13876673a41e3cd21d4d6e587f53d0fb4fd8e5/setuptools);
computed Git blob identities match its checked-in launchers.

Static PE inspection found only `RT_MANIFEST` (24), no `RT_VERSION` (16), no
embedded executable version, and optional-header image version `0.0` in every
launcher. These fields are distinct from a [FILEVERSION/PRODUCTVERSION resource](https://learn.microsoft.com/en-us/windows/win32/menurc/versioninfo-resource).
Distribution version `82.0.1`, manifest schema versions and header zero values
cannot supply eight independent launcher versions.

**Missing evidence:** an authoritative launcher version declaration tied to these
exact bytes. A claim about the C source and toolchain that compiled them would
additionally need a build attestation or reproducible-build receipt; checked-in
binary equality does not establish that stronger claim.

**Next owner:** the existing #369 inventory maintainer should take this digest set
to the setuptools launcher/package maintainers. If launchers are intentionally
unversioned, the inventory representation requires explicit review while retaining
every delivered component and the current refusal behavior.

### W&B core: one entry

The retained binary equals the member `wandb/bin/wandb-core` in the exact locked
[official PyPI wheel](https://pypi.org/pypi/wandb/0.26.1/json)
`wandb-0.26.1-py3-none-manylinux_2_28_x86_64.whl` (27,192,831 bytes), SHA-256
`a2c8eeec8706dcd2872e69c3b4d20ec523082fdb4440295491556e219ad2aa67`.
Its `RECORD` confirms the binary hash above and size 44,695,568 bytes.

Static Go build-info decoding records compiler `go1.26.2`, build path
`command-line-arguments`, and the actual entry
`dep github.com/wandb/wandb/core (devel)`. All other 134 dependency versions match
the retained SBOM. The linker settings embed
`main.commit=59b1b3babb306ddb0f0eb4242e1158c260dd8447`, matching the upstream
release tag; [the producer's build code](https://github.com/wandb/wandb/blob/59b1b3babb306ddb0f0eb4242e1158c260dd8447/core/hatch.py)
explains how that claim is injected. The binary has no normal main-module version
or `vcs.revision`, `vcs.time`, or `vcs.modified` metadata.

The [Go proxy](https://proxy.golang.org/github.com/wandb/wandb/core/@v/59b1b3babb306ddb0f0eb4242e1158c260dd8447.info)
resolves that source revision to `v0.0.0-20260423020753-59b1b3babb30`. This is a
source identity, not evidence that the binary was built from a clean copy of that
source. The inspected PyPI wheel provenance endpoint returned 404. Neither Python
`0.26.1`, compiler `go1.26.2`, nor the source pseudo-version was copied into the
Go component version.

**Missing evidence:** producer-authenticated provenance linking the exact wheel or
binary digest to its source tree, revision and modifications, sufficient for the
existing inventory owner to accept a truthful module identity.

**Next owner:** the existing #369 inventory maintainer, with W&B release/package
maintainers supplying the producing-build evidence. The embedded `(devel)` entry
and retained `UNKNOWN` must remain visible until that decision is supported.

### Gradio generated server: one entry

The child manifest is byte-identical to the member
`gradio/templates/node/build/package.json` in the exact locked
[official PyPI wheel](https://pypi.org/pypi/gradio/6.19.0/json)
`gradio-6.19.0-py3-none-any.whl` (31,278,296 bytes), SHA-256
`da6c947afca06392f31068c9077e74763a4eb2b81097879dd88b2a1bf28b518e`.
Wheel `RECORD` confirms the 106-byte manifest's hash and size. Parent Python
`METADATA` and `gradio/package.json` also match. The installed `RECORD` hash differs
from the wheel's `RECORD`; whole-installation equality is not claimed.

The child declares `name: gradio-server-app`, `type: module`, and dependency
`http-proxy: ^1.18.1`, with **no version**. Its wheel lockfile root also has no
version. [PyPI's published provenance](https://pypi.org/integrity/gradio/6.19.0/gradio-6.19.0-py3-none-any.whl/provenance)
names source commit `1af4a6686a3b7ce32cb1c17598e75e54854de481`; its subject digest
matches the wheel. This inspection did not independently verify the Sigstore
signature chain. At that commit, [after_build.js](https://github.com/gradio-app/gradio/blob/1af4a6686a3b7ce32cb1c17598e75e54854de481/js/app/after_build.js)
explicitly generates the unversioned manifest.

The [source workspace](https://github.com/gradio-app/gradio/blob/1af4a6686a3b7ce32cb1c17598e75e54854de481/js/app/package.json)
is private `@self/app@2.2.2`, a different identity. Direct public npm reads for
`gradio-server-app` and `gradio/6.19.0` returned 404 at inspection time. Neither
workspace `2.2.2` nor parent Gradio `6.19.0` is an authoritative child version.
The manifest hash binds this metadata file, not every bundled executable asset.

**Missing evidence:** an authoritative version or release-identity mapping for
the generated child itself, or an explicitly reviewed representation of the
intentionally unversioned bundled application that preserves component coverage.

**Next owner:** the existing #369 inventory maintainer, with Gradio's build/package
maintainers supplying the child-identity declaration.

## Ownership, verification and next gate

The pre-change ownership audit compared all 55 open PRs, including #369, with the
previous audit and completed every missing file list. All observed heads were
unchanged. None of the 54 sibling PRs touches this receipt or
`docs/container-vulnerability-checks.md`. Current `/docs/` CODEOWNER is
`@edithatogo`; #369 has no assignee, requested reviewer, formal review or inline
review thread. Its three existing conversation comments are automated manuscript
scores; no ownership-transfer instruction was found. This records visible GitHub
ownership evidence, not unseen or unpushed work.

The [active master ruleset](https://github.com/edithatogo/nlp-policy-nz/rules/20678004)
requires the following six checks. Results below belong **only** to inspected
head `069010cd14a78298e6da398f4f3f2ac5138eb507`:

| Required check | Result on inspected head |
| --- | --- |
| `fast (ubuntu-latest, 3.12)` | [failure](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574886/job/135862253759) |
| `fast (windows-latest, 3.12 smoke)` | [success](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574886/job/135862254272) |
| `containerized-ci` | [success](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574397/job/135862252257) |
| `metamorphic and contract checks` | [success](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574418/job/135862252927) |
| `review` | [success](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574415/job/135862252851) |
| `staging` | [success](https://github.com/edithatogo/nlp-policy-nz/actions/runs/44609574318/job/135862252191) |

The automated `review` status is not an independent approval of this receipt.
Any later documentation head needs its own check results. The amd64 advisory job
remains an inventory error. The existing runtime arm64 packaging and Linux
dependency-audit blockers remain with their current owners and are not modified
by this handoff. No receiving-main qualification is claimed while #369 is draft
and unmerged.

Verification for this investigation consisted of retained-artifact checksums,
OCI metadata/hash links, exact source-tree/lock binding, package-archive and member
hash comparisons, `RECORD`/Conda path manifests, static PE/Go metadata reads, and
comparison with authoritative upstream package metadata and source. An independent
cross-check reconfirmed all ten retained file hashes against the official wheel
members. No downloaded package or binary was executed. No new image build,
workflow dispatch/rerun, Syft catalogue, Grype engine/database scan, exploit test,
or full `pixi run check` was run for this evidence-only investigation.

The **next gate** is receipt of the missing producer identity evidence and review
by the existing #369 inventory owner. Any supported correction must preserve the
raw SBOM, retain every component, and identify the exact source, file digest and
meaning of each version. Only then can the unchanged fail-closed inventory
preflight be requalified and an actual Grype engine/database scan establish an
amd64 runtime vulnerability baseline. No component was excluded, no version was
guessed, and no severity/error rule was weakened.
