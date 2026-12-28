"""Regression checks for the documented Python matrix and frozen CI installs."""

import json
import tomllib
from pathlib import Path
from urllib.parse import urlsplit

import yaml
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name

ROOT = Path(__file__).resolve().parents[1]
LANES = {
    "py311": "3.11",
    "py312": "3.12",
    "py313-experimental": "3.13",
    "py314-experimental": "3.14",
    "default": "3.12",
    "production": "3.12",
    "cpu": "3.12",
    "gpu": "3.12",
    "profiling": "3.12",
    "unstructured": "3.12",
}


def test_pixi_default_and_experimental_environments_are_explicit() -> None:
    """Bind each lane to both the selected feature and its real interpreter range."""
    manifest = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert manifest["dependencies"]["python"] == ">=3.11.18,<3.15"
    assert project["requires-python"] == ">=3.11.18"
    for name, minor in LANES.items():
        feature = "py" + minor.replace(".", "")
        profile = name if name in {"gpu", "profiling", "unstructured"} else "cpu"
        features = [feature, profile]
        if name == "py312":
            features.append("container")
        assert manifest["environments"][name] == features
        assert manifest["feature"][feature]["dependencies"]["python"] == minor + ".*"
    for name in ("language-id", "mutation", "security"):
        isolated = manifest["environments"][name]
        assert isolated["features"] == ["legacy312", name]
        assert isolated["no-default-feature"] is True
    assert manifest["feature"]["legacy312"]["dependencies"]["python"] == "3.12.*"


def test_spacy_and_torch_are_gated_before_python_314() -> None:
    """Check actual dependency groups and leave the 3.14 runtime probe free of ML."""
    manifest = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    dependencies = manifest["pypi-dependencies"]
    for name in ("spacy", "en-core-web-sm", "torch", "bitsandbytes", "accelerate", "peft", "trl"):
        assert dependencies[name]["env-markers"] == "python_version < '3.14'"

    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    ml = project["optional-dependencies"]["ml"]
    for name in ("spacy", "torch", "bitsandbytes"):
        group = project["dependencies"] if name == "spacy" else ml
        (requirement,) = [r for r in map(Requirement, group) if r.name == name]
        assert requirement.specifier == SpecifierSet(dependencies[name]["version"])
        assert str(requirement.marker) == 'python_version < "3.14"'
    for group in ("training", "unstructured"):
        for dependency in map(Requirement, project["optional-dependencies"][group]):
            if dependency.name == "wandb":
                continue
            # Transitive dependencies can restore torch or spaCy even if the direct pins are gated.
            assert dependency.marker is not None
            for minor in ("3.11", "3.12", "3.13", "3.14", "3.15"):
                active = dependency.marker.evaluate(
                    {"python_version": minor, "platform_system": "Linux"}
                )
                assert active == (minor in {"3.11", "3.12", "3.13"})
    graph = [r for r in map(Requirement, project["dependencies"]) if r.name == "networkx"]
    for minor in ("3.11", "3.12", "3.13", "3.14"):
        (active,) = [
            r for r in graph if not r.marker or r.marker.evaluate({"python_version": minor})
        ]
        assert ("3.6.1" in active.specifier) == (minor == "3.11")
        assert ("3.7" in active.specifier) == (minor != "3.11")


def _check_image_requirements(
    wheels: dict[str, dict[str, str]], platform: str, python_version: str
) -> None:
    """The offline wheel build and CLI must work without resolving anything else."""
    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    platforms = {"win-64": "win32", "linux-64": "linux", "osx-arm64-macos-14-0": "darwin"}
    markers = {
        "sys_platform": platforms[platform],
        "python_version": python_version.rsplit(".", 1)[0],
        "python_full_version": python_version,
    }
    for line in metadata["build-system"]["requires"] + metadata["project"]["dependencies"]:
        request = Requirement(line)
        if request.marker and not request.marker.evaluate(markers):
            continue
        name = canonicalize_name(request.name)
        assert name in wheels, (platform, line)
        assert wheels[name]["version"] in request.specifier, (platform, line)


def test_frozen_profiles_select_compatible_wheels_on_each_platform() -> None:
    """A frozen installation must receive the tested version, even with a stale lock."""
    lock = yaml.safe_load((ROOT / "pixi.lock").read_bytes())
    packages = {entry["pypi"]: entry for entry in lock["packages"] if "pypi" in entry}
    stack = {"spacy", "torch", "bitsandbytes", "en-core-web-sm"}
    for name, minor in LANES.items():
        platforms = lock["environments"][name]["packages"]
        assert set(platforms) == {"osx-arm64-macos-14-0", "linux-64", "win-64"}
        for platform, refs in platforms.items():
            conda = [row["conda"].rsplit("/", 1)[-1] for row in refs if "conda" in row]
            (python,) = [pkg for pkg in conda if pkg.startswith("python-3.")]
            assert python.startswith(f"python-{minor}."), (name, platform, python)
            wheels = [packages[row["pypi"]] for row in refs if "pypi" in row]
            by_name = {p["name"].replace("_", "-").lower(): p for p in wheels}
            if name == "py312":
                _check_image_requirements(by_name, platform, python.split("-")[1])
            if minor == "3.14":
                assert stack.isdisjoint(by_name), (name, platform)
            else:
                assert stack <= by_name.keys(), (name, platform)
                for package in stack | {"numpy"}:
                    url = urlsplit(by_name[package]["pypi"])
                    assert url.path.endswith(".whl"), (name, platform, package)
                    if package == "en-core-web-sm":
                        # The direct release has no separate sha256 field in Pixi.
                        assert (
                            url.fragment
                            == "sha256=1932429db727d4bff3deed6b34cfc05df17794f4a52eeb26cf8928f7c1a0fb85"
                        )
            if minor == "3.11":
                assert by_name["networkx"]["version"].startswith("3.6.")


def test_isolated_tools_have_complete_runtime_dependencies() -> None:
    """The isolated profiles cannot inherit packages from the main Python environment."""
    manifest = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    lock = yaml.safe_load((ROOT / "pixi.lock").read_bytes())
    wheels = {entry["pypi"]: entry["name"] for entry in lock["packages"] if "pypi" in entry}
    for feature, required in {
        "language-id": {"msgspec"},
        "mutation": {"mutatest", "setuptools", "pytest", "hypothesis", "pydantic", "pyarrow"},
    }.items():
        assert required <= manifest["feature"][feature]["pypi-dependencies"].keys()
        platforms = lock["environments"][feature]["packages"]
        assert set(platforms) == {"linux-64", "osx-arm64", "win-64"}
        for platform, refs in platforms.items():
            names = {wheels[ref["pypi"]] for ref in refs if "pypi" in ref}
            assert required <= names
            if feature == "language-id":
                assert "spacy" not in names
                assert ("lingua-language-detector" in names) == (platform != "win-64")


def test_fast_ci_starts_the_archive_launcher_in_its_own_environment() -> None:
    """Archive tests can pass when the mutation launcher cannot import setuptools."""
    fast = yaml.safe_load((ROOT / ".github/workflows/ci-fast.yml").read_bytes())
    steps = fast["jobs"]["ubuntu"]["steps"]
    smoke = next(
        step
        for step in steps
        if step.get("name") == "Check isolated language detection and archive test environments"
    )
    commands = [line.strip() for line in smoke["run"].splitlines()]
    assert "if" not in smoke
    assert not smoke.get("continue-on-error")
    assert "pixi run --locked -e mutation python scripts/run_mutatest_compat.py --help" in commands
    assert (
        "pixi run --frozen -e mutation python -m pytest tests/test_archive_assurance.py tests/test_archive_schema.py -q"
        in commands
    )


def test_ci_checks_actual_runtime_and_the_committed_matrix() -> None:
    """Exercise these checks in the existing smoke lane, including frozen installs."""
    workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "tests/test_runtime_matrix.py" in workflow
    fast = (ROOT / ".github/workflows/ci-fast.yml").read_text(encoding="utf-8")
    assert "tests/test_runtime_matrix.py" in fast
    assert "sys.version_info[:2]" in workflow
    assert 'os.environ["PYTHON_VERSION"]' in workflow


def test_renovate_keeps_interpreter_changes_out_of_branch_automerge() -> None:
    """The final rule must supersede the generic non-major branch rule."""
    config = json.loads((ROOT / "renovate.json").read_text(encoding="utf-8"))
    rule = config["packageRules"][-1]
    assert set(rule["matchManagers"]) == {"pixi", "pep621"}
    assert set(rule["matchPackageNames"]) == {"python", "networkx"}
    assert rule["automerge"] is False
    assert rule["automergeType"] == "pr"
    assert "auto-merge" not in rule["labels"]


def test_fast_and_full_ci_reject_a_stale_pixi_lock_before_install() -> None:
    """Prevent frozen CI from masking a failing locked Conductor setup."""
    for workflow, jobs in (("ci.yml", ("ci",)), ("ci-fast.yml", ("ubuntu", "windows"))):
        document = yaml.safe_load((ROOT / ".github/workflows" / workflow).read_bytes())
        for job in jobs:
            steps = document["jobs"][job]["steps"]
            commands = [step.get("run", "") for step in steps]
            check = commands.index("pixi lock --check --offline --no-install")
            install = next(
                i for i, cmd in enumerate(commands) if cmd.startswith("CI=true pixi install")
            )
            assert check < install
            assert "--frozen" in commands[install]


def test_optional_tools_stay_out_of_incompatible_runtime_groups() -> None:
    """Keep the supported package floors without silently reverting the setuptools update."""
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    project = data["project"]
    groups = project["optional-dependencies"]
    assert not any(line.startswith("mutatest") for line in groups["dev"])
    assert any(line.startswith("mutatest>=") for line in groups["mutation"])
    uv = data["tool"]["uv"]
    pairs = [{member["extra"] for member in pair} for pair in uv["conflicts"]]
    for conflict in ({"dev", "mutation"}, {"api", "vllm"}, {"ml", "vllm"}):
        assert conflict in pairs
    assert "setuptools>=84.1.0" in uv["constraint-dependencies"]
    (lingua,) = [
        r for r in map(Requirement, project["dependencies"]) if r.name == "lingua-language-detector"
    ]
    (engine,) = map(Requirement, groups["vllm"])
    assert engine.name == "vllm"
    assert engine.marker is not None
    assert lingua.marker is not None
    for minor in ("3.11", "3.12", "3.13", "3.14", "3.15"):
        for system in ("linux", "win32", "darwin"):
            env = {"python_version": minor, "sys_platform": system}
            assert lingua.marker.evaluate(env) == (minor == "3.12" and system != "win32")
            assert engine.marker.evaluate(env) == (minor == "3.11" and system == "linux")


def test_arm64_image_uses_locked_build_tools() -> None:
    """The ARM64 environment must install the checkout without another resolution."""
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    group = project["dependency-groups"]["container-build"]
    assert set(group) == {"pip", *project["build-system"]["requires"]}
    by_name = {p["name"]: p for p in lock["package"]}
    locked = by_name["nlp-policy-nz"]["dev-dependencies"]["container-build"]
    assert {dep["name"] for dep in locked} == {Requirement(raw).name for raw in group}
    for raw in group:
        req = Requirement(raw)
        pkg = by_name[req.name]
        assert pkg["version"] in req.specifier
        assert any(
            wheel["url"].endswith("none-any.whl") and wheel["hash"].startswith("sha256:")
            for wheel in pkg["wheels"]
        )
