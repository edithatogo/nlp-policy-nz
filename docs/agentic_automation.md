# Agentic Automation

This repository uses deterministic repo-side automation to support agentic workflows.

## Workflows

- `agent-review.yml` runs the existing `lint-ci` Ruff targets, `typecheck` over `src`,
  and smoke and Track 43 tests in the frozen `py312` environment. The required
  `review` job reports each step's actual outcome in the Actions job summary.
  Failed or missing results block approval. Each check still runs if a sibling
  fails. A setup failure stops the job before reporting. The job uses read-only
  access, posts no PR approval and calls no model or paid review service.
- `auto-fix-ci.yml` attempts lint and formatting fixes, then commits them when the PR branch is writable.
- `conductor-advance.yml` advances completed Conductor tracks when their plans are fully marked done.
- `self-healing-ci.yml` reacts to failed CI runs and replays the auto-fix path before opening a repair PR.

## Owner-requested maintenance

Use **Local agent maintenance** on the public default branch for a focused
issue, conflict resolution, PR preparation, quality, safety, privacy,
documentation or Conductor task. Supply only public or synthetic text.
The workflow runs a local CPU model on standard Linux and calls no paid
model or review service. The existing read-only PR checks remain separate.

1. Keep `dry_run` on and `allow_write_branch` off. Inspect the candidate diff
   and the validation results. Treat the artifacts as public.
2. To request a new proposal branch, the owner must turn `dry_run` off and
   `allow_write_branch` on. A fresh run can produce a different patch.
3. Review the actual branch against its base and use the normal PR checks.
   The publisher cannot approve or merge a PR. It creates no release.

The check uses the locked PyYAML wheel and the local workflow tests.
Other changes still need their relevant Pixi checks. Remove the caller to
disable this option.

## Scripts

- `scripts/agent_review.py` renders a markdown review from gate results.
- `scripts/ci_auto_fix.py` runs the lint/typecheck repair sequence.
- `scripts/conductor_advance_agent.py` updates Conductor registry state when a plan is complete.
- `scripts/llm_judge_eval.py` scores model outputs with deterministic judge metrics.
- `scripts/jules_integration.sh` provides a shell entrypoint for GPU dispatch payloads.

## Operating Notes

- These workflows are designed to be deterministic and testable in repo CI.
- GPU-specific jobs retain their own external runtime and access requirements.
