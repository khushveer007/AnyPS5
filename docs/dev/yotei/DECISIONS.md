# Yōtei decisions

Record each adopted choice with the affected milestone, reason and condition for reconsideration. Link a replacement to the old entry when a choice changes.

## GPU-001 renderer boundary

Keep the [November 17 source](https://github.com/Celegans12/AnyPS5-Ghost-of-Yotei/tree/169a6723a9a0ed35058fc6e681f6f06a4761a7a0) as the reference. It has an independent AGC driver and SPIR-V compiler. Build the Rust Vulkan path alongside it so each operation can be compared before integration. Keep Kyty out of the graphics path. Revisit the integration boundary if matching readback requires moving ownership of buffers or synchronization.

## GPU-001 graphics API

Use Vulkan through Rust's `ash` bindings on Windows x64. The [existing renderer](../ARCHITECTURE.md#graphics) already consumes SPIR-V. Reassess the API if a reproducible driver limitation prevents correct execution or measurements identify a bottleneck specific to Vulkan.

## GPU-001 shared memory

Keep one lead writer for all four records. Independent agents can investigate or test separate changes and return their results. Validate the handoff against a version of the records before replacement. This detects stale saves within a checkout. Git still needs to reconcile independently edited branches.
