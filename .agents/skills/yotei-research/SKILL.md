---
name: yotei-research
description: Investigate a Yōtei backend question using pinned source, graphics specifications and experiments. Use for feasibility, competing designs, upstream changes or uncertain hardware behavior.
---

# Research a renderer question

Start with the decision the result would change. Search for the milestone, symbol or symptom. Reuse applicable evidence, including failed experiments. Before repeating a failed experiment, name the changed condition or the uncertainty a repeat would resolve. [Findings](../../../docs/dev/yotei/FINDINGS.md) · [Decisions](../../../docs/dev/yotei/DECISIONS.md)

- Trace the caller through the [graphics path](../../../docs/dev/ARCHITECTURE.md#graphics). Separate the pinned C++ implementation, newer upstream behavior and proposals for Rust.
- Check Vulkan requirements against the relevant Khronos specification section. For shader semantics, distinguish what the spec guarantees from a device observation. Consult the [hardware oracle limits](../../../docs/dev/HW_ORACLE.md#limits) when relevant.
- Cite the source revision and symbol or a direct URL. Label external results with the branch, hardware, workload and settings they cover. Mark missing details as unknown.
- Compare alternatives on the same correctness, portability and frame-time criteria. Name a result that would change the recommendation and the smallest test that could produce it.

The lead may delegate an independent check that could change the recommendation. Give the subagent one question, the relevant revision or spec section, and a stopping point. Subagents report citations, observations and limits only to the lead. The lead alone delegates and writes shared project memory.

When sources disagree, compare their revisions, conditions and claims. Preserve both with citations and identify the smallest check that would resolve any remaining conflict. For a project investigation, record durable evidence and unresolved assumptions in findings and adopted choices in decisions. For a question alone, answer with the evidence and its limits. [Saving progress](../../../docs/dev/YOTEI.md#saving-progress)
