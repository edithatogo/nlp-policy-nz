"""Contract for owner-dispatched maintenance alongside the read-only review."""

from pathlib import Path
from unittest import TestCase

import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/local-agent-maintenance.yml"


class TestLocalMaintenance(TestCase):
    """Keep publication opt-in and confined to the pinned workflow."""

    def test_authority(self) -> None:
        """Allow only the owner on the public default branch."""
        workflow = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
        events = workflow[True]  # PyYAML resolves the unquoted Actions key "on" to True.
        assert set(events) == {"workflow_dispatch"}
        assert workflow["permissions"] == {}
        assert set(workflow["jobs"]) == {"maintain"}
        job = workflow["jobs"]["maintain"]
        assert job["if"] == (
            "github.event.repository.private == false && "
            "github.repository_owner_id == '15080672' && "
            "github.actor_id == github.repository_owner_id && "
            "github.triggering_actor == github.repository_owner && "
            "github.ref == format('refs/heads/{0}', github.event.repository.default_branch)"
        )
        assert "secrets" not in job
        assert job["permissions"] == {
            "contents": "write",
            "issues": "read",
            "pull-requests": "read",
        }

    def test_proposal(self) -> None:
        """Pin the reviewed code and require both publishing choices."""
        workflow = yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))
        inputs = workflow[True]["workflow_dispatch"]["inputs"]
        assert inputs["dry_run"]["default"] is True
        assert inputs["allow_write_branch"]["default"] is False
        job = workflow["jobs"]["maintain"]
        options = job["with"]
        pin = "06cbb4d763719f0ef00ea22b519c9f496482b8de"
        assert job["uses"] == (
            f"edithatogo/repository-standards/.github/workflows/local-agent-maintenance.yml@{pin}"
        )
        assert options["standards_ref"] == pin
        assert options["dry_run"] == "${{ inputs.dry_run != false }}"
        assert options["allow_write_branch"] == "${{ inputs.allow_write_branch == true }}"
        assert "allow_write_pr" not in options
