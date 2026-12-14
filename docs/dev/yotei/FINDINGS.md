# Yōtei findings

Keep reusable results, including failed attempts. Head each entry with a milestone and a searchable symptom or symbol. Give the revision or source, test conditions, observed result, limits and next check. Distinguish local measurements, external reports and hypotheses. Link superseding evidence when a conclusion changes.

## GPU-000 capture validation

Local check on Linux at `169a6723a9` with Vulkan headers `2fa203425e`. The [capture test](../YOTEI.md#first-test) passed the round trip and all four optional policies. Expected diagnostics include disabled capture at the entry and byte limits and on an invalid directory. This test needs no Vulkan device.

## GPU-002 pipeline fixture

At `169a6723a9`, the [synthetic shader](../../../core/libs/prx/libSceAgcDriver/tools/ComputePipelineFixture.hpp) returns without writing output. [Compute replay](../BUILD.md#compute-pipeline-replay) creates a pipeline without dispatching. Use an output-writing shader and compare readback for GPU-001.

## GPU-005 performance baseline

[Community measurements](https://github.com/boykopovar/AnyPS5/discussions/21698) used a stationary save, warmed caches and multiple renderer branches. These are external observations. Establish a baseline on the target Windows machine before claiming a speedup.

The [comparison tool](../../../tools/performance_compare.py) can check recorded configuration but cannot verify that the scenes match. Record the save location, camera, workload and measurement window for both runs. Keep actual saves and traces outside the repository.

With the synthetic window summary in [the comparison tests](../../../tools/tests/test_performance_compare.py), `trace_digest.py` on JSONL exited successfully with no intervals. It reads only periodic records in that mode. Pass the matching compressed trace to inspect a frame window.

## GPU-001 interrupted checkpoint

The original resume helper at `19cdcce657` accepted a heading alone and could omit a malformed open item while reporting completion. A second check showed that checking only the state file during a save missed a concurrent findings edit. [Regression tests](../../../tools/tests/test_yotei_resume.py) cover both failure modes and recovery after interrupted writes.
