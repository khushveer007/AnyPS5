---
name: yotei-research
description: Investigate a Yōtei backend question using pinned source, graphics specifications and experiments. Use for feasibility, competing designs, upstream changes or uncertain hardware behavior.
---

# Research a renderer question

Start with the decision the result would change. Search [findings](../../../docs/dev/yotei/FINDINGS.md) and [decisions](../../../docs/dev/yotei/DECISIONS.md) for the milestone, symbol or symptom. If the evidence still applies, reuse it.

- Trace the caller through the [graphics path](../../../docs/dev/ARCHITECTURE.md#graphics). Separate the pinned C++ implementation, newer upstream behavior and proposals for Rust.
- Check Vulkan requirements against the relevant Khronos specification section. For shader semantics, distinguish what the spec guarantees from a device observation. Consult the [hardware oracle limits](../../../docs/dev/HW_ORACLE.md#limits) when relevant.
- Cite the source revision and symbol or a direct URL. Label external results with the branch, hardware, workload and settings they cover. Mark missing details as unknown.
- Compare alternatives on the same correctness, portability and frame-time criteria. Name a result that would change the recommendation and the smallest test that could produce it.

For a project investigation, save durable evidence and unresolved assumptions in the findings register. Record a decision only once adopted. For a question alone, answer with the evidence and its limits.
