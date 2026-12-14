# AGENTS.md

## Yōtei Rust and Vulkan work

- On a fresh session or after a context reset, run `python3 tools/yotei_resume.py` from the root. It reads the [handoff](docs/dev/yotei/STATE.md), [roadmap](docs/dev/YOTEI.md#milestones), Git status and recent commits. Reconcile stale state with the actual diff, including staged and untracked work. Preserve unrelated edits. The current user request takes priority.
- For investigations use [research](.agents/skills/yotei-research/SKILL.md), [debugging](.agents/skills/yotei-debug/SKILL.md) or [benchmarking](.agents/skills/yotei-benchmark/SKILL.md) as needed. Search prior [findings](docs/dev/yotei/FINDINGS.md) and [decisions](docs/dev/yotei/DECISIONS.md) by task or symptom. Keep the C++ reference and the Kyty-independent graphics path.
- [Plan](.agents/skills/yotei-plan/SKILL.md) one measurable change. Replan when evidence invalidates a step. Check earlier failures before retrying. [Review](.agents/skills/yotei-review/SKILL.md) the integrated change and its acceptance evidence.
- Use [subagents](docs/dev/YOTEI.md#subagents) for independent work or a focused second review when useful. Give each a bounded task and disjoint files. Keep small tasks solo. No nested delegation or simultaneous runs on the benchmark machine.
- The lead alone updates shared memory, commits and publishes. Subagents return evidence and uncertainties. The lead resolves conflicting findings and [checkpoints](.agents/skills/yotei-checkpoint/SKILL.md) before long runs, after results or blockers, and before pausing. Use the [versioned save procedure](docs/dev/YOTEI.md#saving-progress).
- Read only the relevant [subsystem guidance](docs/dev/YOTEI.md#working-by-subsystem). Use the smallest reproducer that exercises the change.
- Check the result against the reference. For changes to unsafe Rust, ownership or synchronization, review failure paths and resource lifetimes before merging.
- Mark a milestone complete only when its acceptance check passes. Report the test command, result, and any hardware checks still needed. Keep game files, captures, saves, and caches outside Git.

## AnyPS5 conventions

AnyPS5 relinks PS5 executables into native Linux or Windows programs that run against reimplemented system libraries; it is not an emulator. The rules are [CONTRIBUTING.md](CONTRIBUTING.md) and [CONVENTIONS](docs/dev/CONVENTIONS.md); these are the ones agents break.

- No comments in code, except `#endif`, namespace ends, and the licence and copyright notice of code adapted from an upstream source (for example ICU or WebRTC). That notice stays verbatim at the top of the file, with a link to the pinned upstream commit. Attribution facts and known gaps still go in `docs/dev/debt/<library>.md`.
- An export you cannot implement calls `NotImplemented_nid_no_patch(__func__)`; never return a made-up success.
- Implement the function for every input. Never special-case a value, ID or path seen in one title's trace; if the general behaviour is unknown, throw and record it in `docs/dev/debt/<library>.md`.
- New third-party code is a submodule at `3rdparty/<name>`: add its `.gitmodules` entry (`git submodule add <url> 3rdparty/<name>`) and build it from source with CMake. Never `find_package` or copy sources in.
- Known gaps go in `docs/dev/debt/<library>.md`, added, changed or removed through a fragment in `docs/dev/debt/changes/` ([format](docs/dev/TechnicalDebt.md#fragments)). Keep the fork's concise handoff, findings and decisions in `docs/dev/yotei/`. Keep raw reports and logs out of the repository.
- Commit subjects and PR titles are Conventional Commits.
- PR body: copy [the template](.github/pull_request_template.md), keep every line, tick every box, and fill `What`, `Tested`, `Depends on` (#N or none), `Fixes` (Fixes #N or none), `Unblocks` (title ID and discussion, or none), `GPUs tested` (AGC, shader recompiler, VideoOut; otherwise n/a) and `AI-assisted` (yes or no).
- Before starting a function run `python3 tools/pr_overlap.py --names <function>`; before pushing run `python3 tools/check_conventions.py --base origin/main`; before opening run `python3 tools/pr_overlap.py --branch <branch>`.
- Build and test: [BUILD](docs/dev/BUILD.md); a relinker-only change builds with `-DANYPS5_RELINKER_ONLY=ON`.
- A speed claim shows `tools/trace_digest.py` summaries of `main` and of the change from the same machine and scene.
- AGC, shader recompiler and VideoOut changes: run the same focused tests on `main` and the change with `ANYPS5_REQUIRE_VULKAN=1`, `ANYPS5_NO_SHADER_CACHE=1`, `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation` and `VK_LOADER_DEBUG=layer` using `ctest --test-dir build -R <pattern> -V` from the same machine and GPU. Confirm each log shows the loader inserting the layer (`Insert instance layer "VK_LAYER_KHRONOS_validation"`) and neither contains `was not found but was requested by env var VK_INSTANCE_LAYERS`, then compare the logs and confirm the change adds no new `VUID-` validation errors (`ctest` can report `Passed` when validation errors are logged). Use a validation layer at least as new as the `3rdparty/Vulkan-Headers` submodule (`VK_HEADER_VERSION` 335, i.e. layer 1.4.335 or newer); an older layer does not know the `pNext` structs the driver chains (for example `VK_KHR_shader_fma`) and logs a spurious `VUID-VkDeviceCreateInfo-pNext-pNext` that fails every GPU test.
