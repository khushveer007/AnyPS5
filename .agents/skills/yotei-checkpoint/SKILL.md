---
name: yotei-checkpoint
description: Save, validate or recover a Yōtei handoff after a discovery, experiment, interruption, milestone change or agent switch. Use before long runs and before context is exhausted.
---

# Keep the next session recoverable

Only the lead edits shared records. Subagents return evidence, changed files, outstanding work and the next useful check.

Run `python3 tools/yotei_resume.py` at the repo root. Reconcile the handoff with the working tree and recent history. Preserve unrelated work. Collect outstanding agent results or record their scope before pausing.

Follow [saving progress](../../../docs/dev/YOTEI.md#saving-progress). Update findings and decisions as needed. Confirm completed milestones against observed results. Keep blocked tasks open. Write a separate draft and use `--save` with the expected checkpoint version. If it changed, inspect the difference and merge the evidence before retrying. Never overwrite a competing draft.

Read back the checkpoint, check the staged and unstaged changes, and tell the user what remains unverified and whether the handoff is local or shared. Saving grants no permission to publish.
