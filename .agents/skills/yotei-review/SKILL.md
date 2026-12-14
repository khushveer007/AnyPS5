---
name: yotei-review
description: Review a completed Yōtei renderer change for regressions, reference parity and acceptance evidence. Use after a meaningful change or to strengthen a specific weak point.
---

# Review a renderer change

Start with the changed diff, affected callers and milestone acceptance check. Check the behavior against the pinned C++ reference or the CPU oracle specified for the milestone. Inspect the paths the change can break. For unsafe Rust, FFI or synchronization, trace ownership, failed setup and resource teardown through completion. Use only the relevant subsystem guidance. [Milestones](../../../docs/dev/YOTEI.md#milestones) · [Working by subsystem](../../../docs/dev/YOTEI.md#working-by-subsystem)

Run the smallest check that exercises the claimed behavior and inspect its output. Check the actual rendered bytes or readback when the claim involves execution, and follow the applicable Vulkan validation requirements. For a performance claim, verify equivalent work and output before comparing times. Mark missing or skipped checks as unverified and give the exact pending check. [Debugging](../yotei-debug/SKILL.md) · [Benchmarking](../yotei-benchmark/SKILL.md)

Report the highest-impact confirmed findings first, with file and line, failure scenario, and evidence. Identify the most consequential verification gap and one focused way to close it. If fixes are in scope, make the smallest verified correction and rerun the affected check. The lead checkpoints the result and revises the plan when a finding changes the next action. [Saving progress](../../../docs/dev/YOTEI.md#saving-progress) · [Planning](../yotei-plan/SKILL.md)

Review solo by default. If a second perspective would address a material uncertainty, the lead may delegate one focused review with the diff, intended behavior, relevant reference and requested check. Subagents send concise findings and verification gaps only to the lead. The lead alone delegates and writes shared project memory.
