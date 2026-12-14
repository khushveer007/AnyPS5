---
name: yotei-benchmark
description: Design, run or audit a Yōtei performance comparison. Use for CPU or GPU bottlenecks, frame pacing, shader compile time, memory use or before-and-after optimization claims.
---

# Measure a single change

State the metric and the change expected to affect it. Pin both revisions, build flags, host CPU, GPU, driver, OS, game version or synthetic input, resolution, graphics settings, cache state and measurement window. Keep captures outside Git.

Check prior runs for comparable measurements and known failed setups. Repeat a failed setup only to test a changed condition or resolve a named uncertainty. [Findings](../../../docs/dev/yotei/FINDINGS.md)

1. Verify equivalent output and work. Check for missing draws, validation errors, dropped trace events and different inputs. Separate pipeline creation, dispatch, replay throughput and gameplay. Identify whether frame generation is active.
2. Alternate A, B, A, B on the same scene and machine. Assign one runner per machine and keep competing workloads off measured hardware. Keep cold starts separate from warm runs. Match profiling overhead and record run-to-run spread. [Game measurement procedure](../../../docs/dev/GAME_TESTING.md#measuring-performance)
3. For AnyPS5 traces use the existing tools from the repo root. Replace the example paths with the local captures.

```sh
python3 tools/trace_digest.py baseline/aps5-trace-A.json.gz
python3 tools/trace_digest.py candidate/aps5-trace-B.json.gz
python3 tools/performance_compare.py --require-matching-context baseline/aps5-summary.jsonl candidate/aps5-summary.jsonl
```

Use the actual trace filenames next to their summaries. Passing JSONL directly to the digest reads only periodic intervals. Check that each digest shows the intended frames. For multi-window files select the intended trace in each with `--baseline-trace` and `--candidate-trace`. The comparison checks recorded metadata. Verify scene identity separately. For standalone Rust compute, compare validated readback and timings over the same operation count.

The lead may delegate an independent audit of existing captures or summaries if it could change the conclusion. Give the subagent the artifact paths, expected context and one check. Subagents report the command, result and limits only to the lead. The lead alone delegates and writes shared project memory.

Report the unit, individual runs, median and p99 frame time for gameplay, plus the suspected limiting stage. CPU and GPU work can overlap. Check wall time before attributing a win. Compare paired differences for consistent direction and size relative to run-to-run spread. If runs disagree, check workload, cache and measurement windows before pooling results. Report effects within noise, unexplained reversals or missing evidence as inconclusive. If hardware is unavailable, give the exact pending experiment. Record negative results and useful comparisons in findings. [Saving progress](../../../docs/dev/YOTEI.md#saving-progress)
