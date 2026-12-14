---
name: yotei-debug
description: Reproduce and isolate Yōtei crashes, hangs, rendering mismatches, shader errors and Vulkan validation failures. Use when the primary question is why a specific failure occurs.
---

# Isolate the first failure

Check [prior findings](../../../docs/dev/yotei/FINDINGS.md) for the symptom. Pin the revision, input, expected output, actual output and first failing frame or submission. Record hardware, driver, cache state and reproduction rate where they affect the result.

Choose the smallest boundary that reproduces the failure.

- For pipeline creation, use [compute replay](../../../docs/dev/BUILD.md#compute-pipeline-replay). Successful compilation leaves dispatch and readback untested.
- For wrong pixels or data, compare the same input against the CPU or C++ reference. Find the first divergent command, binding or output word. Check lifetimes through fence completion.
- For a hang or device loss, preserve the first diagnostic and last completed submission. Use [device loss reports](../../../docs/dev/BUILD.md#device-loss-reports) and [frame replay](../../../docs/dev/BUILD.md#frame-capture-and-replay). If reducing a capture, require the same failure signature and exit code. A timeout alone can hide a new bug.

Test one explanation at a time. For a requested fix, demonstrate that a focused case fails before the change and passes afterward. For GPU work, follow [validation checks](../../../docs/dev/BUILD.md#repeated-vulkan-validation) and inspect loader and validation output. Treat skipped cases as unverified.

Save the minimal reproduction, ruled-out explanations, and remaining uncertainty in the findings register. If interrupted, put the next discriminating test in the [handoff](../../../docs/dev/yotei/STATE.md).
