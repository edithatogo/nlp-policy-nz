"""Contract tests for the Track 104 CI tier split."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_privacy_workflow_keeps_its_full_history_gate():
    workflow = (ROOT / ".github/workflows/privacy-secrets.yml").read_text(encoding="utf-8")
    assert "schedule:" in workflow
    assert "workflow_dispatch:" in workflow
    assert "fetch-depth: 0" in workflow
    assert "persist-credentials: false" in workflow
    assert "contents: read" in workflow
    assert "contents: write" not in workflow
    assert "profile: ${{ inputs.profile || 'repository' }}" in workflow
    action = "edithatogo/repository-standards/.github/actions/privacy-secrets@"
    (pin,) = re.findall(re.escape(action) + r"([a-f0-9]{40})(?=\s|$)", workflow)
    # Pin the reviewed installer that ignores project constraints during setup.
    assert pin == "7da6e0cf383c478b38edacea404e1a41afe4710d"


def test_full_matrix_is_not_pull_request_triggered():
    workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")

    assert "pull_request:" not in workflow
    assert "schedule:" in workflow
    assert "os: [ubuntu-latest, windows-latest, macos-latest]" in workflow


def test_fast_lane_keeps_security_and_secondary_os_smoke():
    workflow = (ROOT / ".github/workflows/ci-fast.yml").read_text(encoding="utf-8")

    assert "pull_request:" in workflow
    assert "SAST" in workflow
    assert "SBOM" in workflow
    assert "windows-latest, 3.12 smoke" in workflow


def test_benchmark_jobs_use_frozen_pixi_without_implicit_install_or_cache():
    for name in ("benchmark.yml", "benchmark-update.yml"):
        workflow = yaml.safe_load((ROOT / ".github/workflows" / name).read_text(encoding="utf-8"))
        for job in workflow["jobs"].values():
            steps = job["steps"]
            (setup,) = [s for s in steps if s.get("uses", "").startswith("prefix-dev/setup-pixi@")]
            assert setup["with"]["run-install"] is False
            assert setup["with"]["cache"] is False
            commands = [s.get("run", "") for s in steps[steps.index(setup) + 1 :]]
            assert any(cmd.startswith("CI=true pixi install -e py312 --frozen") for cmd in commands)
