# DAK executable integration — Kungen

**Role:** `offline-handbook-reader-content-package`  
**Format:** DAKEXE 1.0 · `wasm32-wasip1` · `dak-wasi-v1`

## Project contract

- Input: Authored curriculum and lesson content
- Input: Versioned language and source references
- Output: Portable offline handbook reader payload
- Output: Content integrity and lesson receipts

## Integration boundary

- Package portable worker logic as a WebAssembly 1.0 core module in `.dak`.
- Keep host presentation, device access, audio, clocks and OS management behind explicit platform adapters.
- Use deterministic seeds and versioned content manifests where the application requires replayable behavior.
- Verify payload integrity before execution; never infer publisher identity from SHA-256.

The authoritative envelope implementation is in [DAK/formats/dak-exec](https://github.com/Ivan-VHS/DAK/tree/main/formats/dak-exec). This contract defines the consuming project's target; native host adapters are not claimed as finished.
