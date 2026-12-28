"""Track 23 quality infrastructure contract tests."""

from __future__ import annotations

import configparser
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_quality_configuration_files_exist() -> None:
    """Coverage, mutation, and documentation artefacts are present."""
    expected_paths = [
        ROOT / ".coveragerc",
        ROOT / "docs" / "build_backend.md",
        ROOT / "docs" / "pydantic_vs_msgspec.md",
        ROOT / "tests" / ".mutatest.toml",
        ROOT / "scripts" / "profile_with_scalene.py",
        ROOT / "scripts" / "benchmark_pipeline_record_msgspec_pydantic.py",
        ROOT / "docs" / "data_quality_monitoring.md",
        ROOT / "tests" / "integration" / "__init__.py",
        ROOT / "tests" / "e2e" / "__init__.py",
        ROOT / ".github" / "workflows" / "quality-alert.yml",
    ]

    missing = [path for path in expected_paths if not path.is_file()]

    assert missing == []


def test_pyproject_has_strict_quality_tooling() -> None:
    """pyproject enables the strict Ruff, basedpyright, and coverage surfaces."""
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))

    selected_rules = set(pyproject["tool"]["ruff"]["lint"]["select"])
    assert {"ANN", "D", "TCH", "YTT", "RET"} <= selected_rules
    assert pyproject["tool"]["basedpyright"]["typeCheckingMode"] == "strict"
    assert pyproject["tool"]["coverage"]["run"]["branch"] is True


def test_coveragerc_matches_pyproject_coverage_policy() -> None:
    """The standalone coverage config is available for CI and local tools."""
    config = configparser.ConfigParser()
    config.read(ROOT / ".coveragerc", encoding="utf-8")

    assert config.get("run", "branch") == "True"
    assert "src" in config.get("run", "source")
    assert "show_missing" in config["report"]


def test_ci_quality_steps_are_wired() -> None:
    """CI runs smoke tests, format, type checking, coverage, and Codecov."""
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")

    assert "Smoke tests" in workflow
    assert "format-ci" in workflow
    assert "typecheck-ci" in workflow
    assert "coverage-ci" in workflow
    steps = yaml.safe_load(workflow)["jobs"]["ci"]["steps"]
    (upload,) = [
        step for step in steps if step.get("uses", "").startswith("codecov/codecov-action@")
    ]
    assert upload["with"]["files"] == "./coverage.xml"
    assert upload["with"]["disable_search"] is True
    assert "workflow_dispatch" in workflow
    assert "Optional mutation tests" in workflow


def test_pixi_quality_tasks_exist() -> None:
    """Pixi exposes the quality commands used by CI and developers."""
    pixi = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    tasks = pixi["tasks"]
    dependencies = pixi["pypi-dependencies"]
    profiling_dependencies = pixi["feature"]["profiling"]["pypi-dependencies"]

    for task in ["lint", "format", "coverage", "mutation", "profile", "typecheck"]:
        assert task in tasks
    assert tasks["typecheck"] == "basedpyright src"
    assert tasks["typecheck-ci"].startswith("basedpyright src/")
    for dependency in ["pytest-cov", "basedpyright"]:
        assert dependency in dependencies
    assert "mutatest" not in dependencies
    assert "mutatest" in pixi["feature"]["mutation"]["pypi-dependencies"]
    assert pixi["environments"]["mutation"]["no-default-feature"] is True
    assert tasks["mutation"].startswith("pixi run --frozen -e mutation mutatest ")
    assert "--testcmds" in tasks["mutation"]
    assert "pixi run --frozen -e py312 python -m pytest tests/" in tasks["mutation"]
    assert "setuptools" in pixi["feature"]["mutation"]["pypi-dependencies"]
    assert "scalene" in profiling_dependencies


def test_quality_alert_workflow_is_wired() -> None:
    """Quality alerting should have a scheduled workflow surface."""
    workflow = (ROOT / ".github" / "workflows" / "quality-alert.yml").read_text(encoding="utf-8")

    assert "schedule:" in workflow
    assert "quality alert" in workflow.lower()
