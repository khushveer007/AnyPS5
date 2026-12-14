---
name: yotei-debug
description: Reproduce and isolate Yōtei crashes, hangs, rendering mismatches, shader errors and Vulkan validation failures. Use when the primary question is why a specific failure occurs.
---

# Isolate the first failure

Search for the symptom, symbol and previous attempts. Reuse evidence from failed experiments that still applies. Before retrying one, name the changed condition or the uncertainty about the earlier run that the retry will test. Pin the revision, input, expected output, actual output and first failing frame or submission. Record hardware, driver, cache state and reproduction rate where they affect the result. [Prior findings](../../../docs/dev/yotei/FINDINGS.md)

Choose the smallest boundary that reproduces the failure.

- For pipeline creation, use [compute replay](../../../docs/dev/BUILD.md#compute-pipeline-replay). Successful compilation leaves dispatch and readback untested.
- For wrong pixels or data, compare the same input against the CPU or C++ reference. Find the first divergent command, binding or output word. Check lifetimes through fence completion.
- For a hang or device loss, preserve the first diagnostic and last completed submission. Use [device loss reports](../../../docs/dev/BUILD.md#device-loss-reports) and [frame replay](../../../docs/dev/BUILD.md#frame-capture-and-replay). If reducing a capture, require the same failure signature and exit code. A timeout alone can hide a new bug.

Test one explanation at a time. For a requested fix, demonstrate that a focused case fails before the change and passes afterward. For GPU work, follow [validation checks](../../../docs/dev/BUILD.md#repeated-vulkan-validation) and inspect loader and validation output. Treat skipped cases as unverified.

If an independent inspection could narrow the search, the lead can give a subagent one artifact and one check, such as tracing the lifetime of a failing buffer through fence completion. Subagents report the revision, command or source location, result and limits only to the lead. The lead alone delegates and writes shared project memory.

When results disagree, check the first failure signature and conditions before treating them as the same bug. Record the minimal reproduction, ruled-out explanations and unresolved discrepancies in findings. Put the next test that distinguishes them in the handoff. [Saving progress](../../../docs/dev/YOTEI.md#saving-progress)
