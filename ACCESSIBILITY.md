# Accessibility Statement & Bottom-Up `WCAG 2.2 AA/AAA` Conformance

Accessibility in `open-contract-verifier` is a first-class, machine-gated structural requirement designed from the ground up so **blind, low-vision, deaf, hard-of-hearing, and motor-disabled engineers, auditors, and legal adopters** can inspect, author, and verify every contract and system graph with zero barriers.

## Built-In Accessibility Guarantees

1. **Screen-Reader & Braille Accessible Multi-Layer Diagrams (`render-diagrams`):**
   - Visual Mermaid graphs alone are opaque to many screen readers and braille displays. Every invocation of `open-contract-verifier render-diagrams` deterministically emits:
     - **Semantic Vector Diagrams (`.svg`):** Valid XML `<svg role="img" aria-labelledby="..." aria-describedby="...">` with explicit `<title>` and `<desc>` elements and **WCAG 2.2 AAA (`>= 12:1`)** contrast (`#FFFFFF` / `#6FFFE9` on `#0B132B`).
     - **Standalone HTML5 Adjacency Matrix ([docs/architecture/accessible_port_adjacency_matrix.html](docs/architecture/accessible_port_adjacency_matrix.html)):** Includes `<html lang="en">`, a `>= 48x48 CSS px` visible-on-focus **"Skip to main content"** link (`<main id="main-content" tabindex="-1">`), a `3px` high-contrast `:focus-visible` ring, semantic `<table>` `<caption>`, `<th scope="col">`, and `<th scope="row">` headers, and `0` horizontal overflow down to `320px` viewport width (`>= 400%` zoom).
2. **Deaf & Hard-of-Hearing Parity:**
   - `100%` of CLI diagnostics, proof reports, and documentation are emitted as deterministic structured JSON and plain text with **`0` audio-only cues**.
3. **Plugin Accessibility Enforcement (`check-plugin`):**
   - `open-contract-verifier check-plugin` rejects any third-party plugin manifest whose `wcag22AccessibleLabelsComplete` invariant is `false`.
