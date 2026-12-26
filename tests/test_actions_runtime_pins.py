from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
APPROVED = {
    # The upstream Node 24 pins adopted in #393 and #394 apply to every caller.
    "actions/checkout": "3d3c42e5aac5ba805825da76410c181273ba90b1",
    "actions/upload-artifact": "cf430e030ddbb5b0abf93d22962f4752f3646cd9",
    "actions/download-artifact": "3e5f45b2cfb9172054b4087a40e8e0b5a5461e7c",
}


def test_checkout_and_artifact_actions_use_approved_node24_commit_pins() -> None:
    references: list[tuple[Path, str, str]] = []
    pattern = re.compile(
        r"uses:\s+(actions/(?:checkout|upload-artifact|download-artifact))@([^\s#]+)"
    )
    for workflow in sorted((ROOT / ".github/workflows").glob("*.y*ml")):
        for action, revision in pattern.findall(workflow.read_text(encoding="utf-8")):
            references.append((workflow, action, revision))

    assert {action for _, action, _ in references} == set(APPROVED)
    failures = [
        f"{path.relative_to(ROOT)}: {action}@{revision}"
        for path, action, revision in references
        if APPROVED[action] != revision
    ]
    assert failures == []
