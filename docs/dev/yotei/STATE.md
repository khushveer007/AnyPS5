# GPU-001 · Ready

**Progress** — The C++ reference is pinned at `169a6723a9`. The Rust backend has no implementation yet.

**Verified** — The [five CPU capture checks](../YOTEI.md#first-test) passed on Linux. They exercise serialization and error handling. Windows Vulkan execution and gameplay remain untested.

**Blockers** — None for coding. Acceptance requires a Windows x64 Vulkan device and the validation layer.

## Handoff

**Next action** — Start a standalone Rust compute test with a CPU reference for a small integer transform. Use 65 elements with 64 invocations per workgroup to exercise the last partial group. Check every word after GPU completion.

**Watch for** — The [pipeline fixture](FINDINGS.md#gpu-002-pipeline-fixture) cannot prove a dispatch ran. Keep the C++ driver intact until the [integration step](../YOTEI.md#milestones).
