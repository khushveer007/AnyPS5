---
name: yotei-plan
description: Plan or revise the next measurable Yōtei Rust/Vulkan milestone step. Use when choosing work or when a discovery, conflicting evidence or a blocker changes the active plan.
---

# Plan the next renderer change

Reconcile the active handoff with the current revision and working tree. Search past findings and decisions for the milestone, symbol or symptom before choosing an experiment. Revisit a failed approach only when you can name the changed condition or missing evidence the retry addresses. [Resuming work](../../../docs/dev/YOTEI.md#resuming-work) · [Findings](../../../docs/dev/yotei/FINDINGS.md) · [Decisions](../../../docs/dev/yotei/DECISIONS.md)

Choose one change that advances the active milestone. Name the affected boundary, the reference revision or expected behavior, the smallest input and check, the pass/fail result, and any required hardware. If an assumption could overturn the choice, investigate it first with the cheapest check that can settle it. [Milestones](../../../docs/dev/YOTEI.md#milestones) · [Research](../yotei-research/SKILL.md)

When evidence conflicts, compare the revisions, inputs, devices and observations each result covers. State which assumption changed, what is still uncertain, and what test could settle the difference. Revise the next action when the evidence changes the design, feasibility or verification. Keep the milestone acceptance check visible. The lead records the evidence or adopted decision and updates the single handoff when the next action changes. [Saving progress](../../../docs/dev/YOTEI.md#saving-progress)

Work solo by default. If independent work would save time, the lead may delegate a bounded source investigation or experiment with the question, revision, paths and stopping point. Subagents return the result, evidence and uncertainty only to the lead. The lead alone delegates and writes shared project memory.
