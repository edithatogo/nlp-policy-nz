# Python Runtime Matrix

The repository keeps dependency claims explicit because the scientific Python
stack does not publish compatible wheels for every Python release at the same
time.

| Lane | Python | Purpose | spaCy/PyTorch stack |
| --- | --- | --- | --- |
| Production | 3.12 | Default local, release, and deployment runtime | Required |
| Compatibility CI | 3.11 | Older supported compatibility lane | Required |
| Experimental | 3.13 | Early compatibility signal | Probe only; no production guarantee |
| Experimental | 3.14 | Resolver and application-runtime probe | Deliberately omitted |

Python 3.14 is not a production target. spaCy 3.8.x, PyTorch, and
bitsandbytes are gated to Python versions below 3.14 in both `pixi.toml` and
`pyproject.toml`. This prevents uv and Pixi from claiming that a 3.14 full NLP
environment is installable when the required wheels are unavailable.

## Environment Profiles

The default and `production` environments are Python 3.12 CPU environments:

```bash
pixi install
pixi install -e production
```

The GPU profile is opt-in and runs a CUDA availability check against the
installed PyTorch build. It requires a Linux host with a working NVIDIA driver:

```bash
pixi install -e gpu
pixi run -e gpu gpu-check
```

The profiling profile is intentionally pinned to Python 3.12 so profiling
results are comparable with production:

```bash
pixi install -e profiling
pixi run -e profiling profile
```

The experimental environments are limited to dependency-resolution and runtime
compatibility checks. They are not included in the full test matrix:

```bash
pixi install -e py313-experimental
pixi install -e py314-experimental
```

When spaCy 4 and the related ML wheels support Python 3.14, the markers and the
experimental lane can be reassessed together. No spaCy 4 migration is implied
by the current configuration.

## Checking changes to the runtime

Run the following from the repository root before accepting an interpreter
or dependency change.

```bash
pixi lock --check --offline --no-install
uv lock --check
pixi run --frozen -e py312 python -m pytest tests/test_runtime_matrix.py
```

The PR and full CI jobs check the Pixi lock before installing. A frozen
install alone can reuse a stale lock. Full CI also checks the interpreter
against the matrix label. The Python 3.11 lane uses NetworkX 3.6.1 because
3.7 requires Python 3.12. Renovate groups Python and NetworkX changes for
review with both manifests and their locks. Confirm the version selected
for each OS before accepting the group.

The image installs Python 3.12 and the checkout in the same environment on
each target. Linux x86-64 uses the locked Pixi `py312` environment. Linux
ARM64 uses the checked universal uv lock with the API and ML extras and
the `container-build` dependency group. The ARM64 interpreter stays under
`/opt/pixi/pythons` so the copied environment can still find it.
Both targets install the checkout offline. The runtime user must import
the installed wheel, the English language package and Narwhals, then run
`nlp-policy-nz --help` without a network or source path override.

Run the Track 38 and runtime matrix tests before changing either path.
When changing the installers, check the Pixi release archives for both
architectures and the uv wheel for Linux ARM64 against their published
digests. Validate the lock with `uv lock --check` before testing ARM64.
Run `docker buildx build --check --platform linux/amd64 .` and repeat with
`linux/arm64`. Keep publication on hold until both images build and pass
their native smoke tests.

The documentation job uses the interpreter named in the first line of
`docs-site/requirements-reference.txt`. That version must satisfy the package
requirement and match the setup step exactly. Changing the minimum supported
Python version alone does not requalify the documentation wheels.

The experimental 3.14 profile omits the training packages that would
reintroduce PyTorch. The optional unstructured extra also needs spaCy.
Keep both stacks below 3.14. The English pipeline wheel remains at 3.8.0
with its [publisher checksum](https://github.com/explosion/spacy-models/releases/tag/en_core_web_sm-3.8.0).

### Separate tool environments

- The optional language identifier uses Python 3.12 on Linux and macOS.
  Pixi keeps it in the `language-id` environment. Install that profile
  separately when testing the optional detector. The profile includes msgspec
  for the result type. The guard loads spaCy only when a tokenizer export
  is requested. To check the import without running a detector, use
  `PYTHONPATH=src pixi run --locked -e language-id python -c "from nlp_policy_nz.guard import LanguageIdentifier"`
  in a POSIX shell.
- Use `pixi run mutation` only for a deliberate mutation run. The CLI uses
  the isolated `mutation` environment and launches tests under `py312`.
  In uv, install the `mutation` and `dev` extras in separate environments.
  Mutatest needs coverage below 6 and pytest-cov requires at least 7.10.6.
  The archive launcher and its focused tests share the locked mutation
  environment, which includes setuptools, Hypothesis, Pydantic and PyArrow.
  To check startup without running mutations, use
  `pixi run --locked -e mutation python scripts/run_mutatest_compat.py --help`.
  Use `pixi run --locked archive-assurance` to run archive assurance.
- Keep the optional [local vLLM evaluation](vllm_local_inference_runtime.md)
  separate from the API and ML extras. Version 0.36 requires FastAPI below
  0.137 and PyTorch 2.14.0. Above Python 3.11 it also requires setuptools
  below 81. The local extra therefore targets Linux Python 3.11 to preserve
  the repository's setuptools 84.1.0 floor. On other interpreters the
  marker omits this optional engine. This does not qualify model execution.
