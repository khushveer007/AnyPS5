# Yōtei Rust and Vulkan backend

Target Windows x64. Keep the AnyPS5 relinker, system libraries, AGC command decoding and SPIR-V recompiler. Implement one graphics operation at a time in Rust using `ash`. The [November 17 C++ implementation](https://github.com/Celegans12/AnyPS5-Ghost-of-Yotei/tree/169a6723a9a0ed35058fc6e681f6f06a4761a7a0) supplies the reference behavior. Neither graphics path needs Kyty.

## Resuming work

Run `python3 tools/yotei_resume.py` from the repository root (`py -3` on Windows). It prints Git status, recent commits, a checkpoint version, the [handoff](yotei/STATE.md) and the active acceptance check. Keep the version for saving. If Python is unavailable, read the handoff and matching milestone and check Git manually.

After interruption, compare `git status -sb`, `git diff`, `git diff --cached`, untracked work and `git log -3 --oneline` with the last verified result. Recheck the claim if the code has moved. A valid checkpoint detects changed records but cannot establish that a written claim is true. A separate clone sees only published commits.

## Saving progress

The lead records progress as each meaningful result lands, before switching experiments, on blockers and before pausing. This limits the work lost to unexpected context resets. Keep credentials, private paths, proprietary data and raw traces outside Git.

1. Search [findings](yotei/FINDINGS.md) by milestone, symptom and symbol. Record new evidence, including failed experiments and what would justify retrying. Document adopted changes in [decisions](yotei/DECISIONS.md). For conflicting results keep both sources, conditions and the test that can resolve them. Flag disputed claims in the handoff until tested.
2. Use one line per milestone in the format below. Only tick an item after its check passes. If new evidence invalidates a completed step, reopen it, identify affected downstream steps and revise the next action. Validate planned edits against existing work.
3. Copy [STATE.md](yotei/STATE.md) into a private draft such as `build-yotei/next.md`. Use a heading like `# GPU-001 · Ready` with status `Ready`, `Running`, `Blocked` or `In review`. Keep the five labeled fields in order, one line each, and the handoff heading. Include changed paths, tests and results, unresolved risks and the exact next action. Use `# Complete` with only Progress and Verified when every item is checked. The tool regenerates the footer.
4. Save with the version from resume, replacing `VERSION` in the command below. The version covers the handoff, roadmap, findings and decisions. If any changed, rerun resume, review the changes and reconcile your draft before using the newly printed version. The read check can flag a stale handoff during an intentional update.
5. Run resume again and review the diff. Include the checkpoint with the corresponding changes when committing. Only the handoff is replaced atomically. Save the other documents before sealing it.

```sh
python3 tools/yotei_resume.py --save build-yotei/next.md --expect VERSION
python3 tools/yotei_resume.py
```

If `STATE.md.tmp` remains, check for a live writer. After it stops, move the temporary file to a separate recovery draft and inspect both versions. If a record is missing or unreadable, preserve any damaged copy and restore readable UTF-8 from a known good revision before resuming. Use `git show HEAD:docs/dev/yotei/STATE.md` to inspect the committed handoff. Preserve newer edits. Saving remains a local operation.

## Subagents

Use one lead. For substantial work, delegate independent research, a minimized reproduction, a bounded implementation or a fresh review when that saves time. Keep simple tasks local. Give each subagent the question, revision, relevant files, expected evidence and stopping point. Assign disjoint write scopes. Only one runner uses the benchmark machine at a time.

Subagents report results, changed paths, commands, failed attempts and uncertainty. They do not spawn workers, write shared records, commit or publish. The lead checks the combined diff and reruns affected tests. Reconcile contradictory reports before changing the plan. Record outstanding work in the handoff before a long run. A fresh agent should check for work in progress before repeating it.

## Skills

Use only the steps needed. A typical loop is plan, research uncertainties, implement, debug failures, benchmark performance changes, review, then checkpoint. Save progress during the loop too. Invoke by name or follow the linked procedure.

| Task | Example request |
| --- | --- |
| [Planning](../../.agents/skills/yotei-plan/SKILL.md) | `$yotei-plan Revise the next step after a failed experiment.` |
| [Research](../../.agents/skills/yotei-research/SKILL.md) | `$yotei-research Check whether the existing compute fixture can verify GPU output.` |
| [Debugging](../../.agents/skills/yotei-debug/SKILL.md) | `$yotei-debug Isolate why the last word differs for a partial workgroup.` |
| [Benchmarking](../../.agents/skills/yotei-benchmark/SKILL.md) | `$yotei-benchmark Compare two runs and flag mismatched settings or scene changes.` |
| [Review](../../.agents/skills/yotei-review/SKILL.md) | `$yotei-review Check readback correctness and resource lifetimes.` |
| [Checkpoint](../../.agents/skills/yotei-checkpoint/SKILL.md) | `$yotei-checkpoint Save results, blockers and the next test.` |

## Milestones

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
