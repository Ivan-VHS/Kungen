# KUNGEN — visual concept refresh

**Status:** visual direction only. This board is not evidence that the current application already renders this interface.

## Direction

A calm, premium workspace for **quiet prism / learning system**. Preserve the product identity and its task model. Use a compact navigation rail, explicit hierarchy, one dominant working surface and a quiet contextual inspector.

**Accent:** `#B7A5E3`. It is an identity signal, not a replacement for semantic status or domain-data colours.

## Design contract

- 8 px spacing rhythm; 12–16 px panel geometry; 44 px preferred touch targets.
- Responsive layout collapses the inspector and metric columns without hiding actions or losing state.
- Opaque, legible work surfaces; restrained elevation and glass only for transient chrome.
- System UI for reading and controls; monospace for code, IDs, measurements and timelines.
- Visible keyboard focus, hover, pressed, selected and disabled states. Status is never colour-only.
- WCAG AA contrast target; honor reduced-motion preferences.
- Preserve native toolkit, current APIs, data formats, keyboard behavior and verified capabilities.

## Navigation profile

- Learning home
- Kihon
- Kata & bunkai
- Renkei
- Practice plan
- Library

## Adoption boundary

Implement through the current source-of-truth UI layer. Do not ship the SVG as a static screenshot background or present its sample data as live. Record implementation and visual-regression evidence separately.
