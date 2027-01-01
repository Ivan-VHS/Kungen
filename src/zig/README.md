# Kungen Zig catalog boundary

This native helper validates bounded half-open lesson/catalog ranges before
consumers traverse a selected slice. It is intentionally content-agnostic: it
does not impose rank order, curriculum doctrine or lesson semantics. Existing
Kungen editorial and catalog formats remain authoritative.

Compiler: Zig 0.17.1 (stable). Run `zig fmt --check build.zig src/root.zig`,
`zig build test` and `zig build`. C ABI declarations are in
`include/ivhs_kungen_zig.h`; no catalog buffers are retained.
