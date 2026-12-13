# Yōtei Rust and Vulkan backend

Target Windows x64. Keep the AnyPS5 relinker, system libraries, AGC command decoding and SPIR-V recompiler. Implement one graphics operation at a time in Rust using `ash`. The [November 17 C++ implementation](https://github.com/Celegans12/AnyPS5-Ghost-of-Yotei/tree/169a6723a9a0ed35058fc6e681f6f06a4761a7a0) supplies the reference behavior. Neither graphics path needs Kyty.

## Milestones

The first unchecked item is the next task. Each item includes its acceptance check.

- [x] **GPU-000 · Reference inputs.** Run the five CPU capture checks below with the pinned Vulkan headers.
- [ ] **GPU-001 · Rust compute.** Dispatch a synthetic integer transform on a Windows Vulkan compute queue. Compare every output word with a CPU reference, including a partial final workgroup. Fail on missing Vulkan, mismatches or validation errors.
- [ ] **GPU-002 · Pipeline compatibility.** Create a compute pipeline from the existing [fixture](../../core/libs/prx/libSceAgcDriver/tools/ComputePipelineFixture.hpp). Match the C++ specialization, descriptor layout and push constants. Check malformed inputs. The fixture exercises pipeline creation only.
- [ ] **GPU-003 · Driver integration.** Pass one supported dispatch through a narrow C ABI. Compare readback with C++ using identical input. Route unsupported work to C++ before submission.
- [ ] **GPU-004 · First draw.** Compare a synthetic offscreen image with the reference and check repeated submission and teardown under Vulkan validation.
- [ ] **GPU-005 · Performance.** Replay the same workload on both paths. Verify output before comparing frame times. Report Windows gameplay measurements separately.

## First test

Run from the repository root in Bash with Git and a C++20 compiler. This exercises the reference capture format and its failure cases without a game, Vulkan device or full runtime build.

```bash
set -e
git submodule update --init --depth 1 3rdparty/Vulkan-Headers
mkdir -p build-yotei
g++ -std=c++20 -O2 -Icore/libs -I3rdparty/Vulkan-Headers/include \
  core/libs/prx/libSceAgcDriver/tests/ComputePipelineCapture.cpp \
  core/libs/prx/libSceAgcDriver/Execution/src/ComputePipelineCapture.cpp \
  -o build-yotei/capture-test
./build-yotei/capture-test
for mode in entry-cap byte-cap io invalid; do
  ./build-yotei/capture-test --optional-"$mode"
done
```

Expect one round-trip success and four policy passes. The size limit and I/O cases intentionally print capture-disabled diagnostics. For the full driver use the [Windows setup](BUILD.md#windows-setup-and-troubleshooting) and [compute replay instructions](BUILD.md#compute-pipeline-replay).

## Working by subsystem

| Change | Start here | Check |
| --- | --- | --- |
| Rust and FFI | [Graphics architecture](ARCHITECTURE.md#graphics) | Keep allocation and destruction with the same owner. Check lengths, layout and ABI. Contain panics and exceptions on their own side. |
| Memory and queues | [Vulkan device](../../core/libs/prx/libSceAgcDriver/Execution/src/VulkanDevice.cpp) | Trace the last writer, dependent reads and completion signal. Wait for completion before reusing or freeing a resource. |
| Shaders | [Compute replay](BUILD.md#compute-pipeline-replay) | Compare output and binding metadata. Check cold and warm caches separately when translation changes. |
| Debugging | [Frame replay](BUILD.md#frame-capture-and-replay) | Reduce the failure to the first divergent operation. Keep a synthetic regression case. |
| Optimization | [Tracing](TRACING.md#performance-captures) and [game testing](GAME_TESTING.md#measuring-performance) | Alternate baseline and candidate on the same GPU, driver, scene, settings and cache state. Record median and p99 frame times and check for missing work. |
