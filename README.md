# `open-contract-verifier`

**Formal Closed-Contract Compiler (`Closed ITU-T ASN.1 <-> ISO SMT-LIB v2`), Microsoft `Z3` Hierarchical Black-Box Topology & Deontic Legal Prover, and `WCAG 2.2` Multi-Layer Diagram Generator**

`open-contract-verifier` enforces a strict two-tier engineering law—**the Formal Verifier gates the Contracts, and the verified Contracts gate the Black-Box Implementations**—without peeking inside any black-box node and without permitting open "unknown extension" wildcards.

---

## Why Closed Algebraic Contracts (`0` Wildcards)?

Leaving open extension holes (`ASN.1 ...`, `<xs:openContent>`, `<xs:any>`, `additionalProperties: true`, or unchecked trailing wire bytes) breaks formal verification and opens covert secret-exfiltration channels:
- **Canonical Bijection Guard (`encode(decode(w)) == w`):** Stock ASN.1 decoders ignore trailing bytes appended after valid `DER`/`UPER` frames and unknown `XER`/`JER` keys. `CanonicalBijectionCodec` enforces exact declared field parity plus byte-for-byte canonical re-encoding equality across `DER`, `UPER`, `XER`, and `JER`.
- **Exact 1-to-1 Bijection (`Runtime ASN.1 <-> Compile-Time ISO SMT-LIB v2`):** Runtime sockets carry compact, microsecond-decoded `ITU-T ASN.1` (`UPER` bit-packed frames shrinking wire payloads by `>85%`, `DER` canonical storage/cryptographic records, and closed `JER`/`XER` UI views), while compile-time and CI gates automatically compile `.asn` 1-to-1 into `ISO SMT-LIB v2` `(declare-datatypes)` and prove every invariant in Microsoft `Z3`.
- **Closed Schema Upgrades via `Z3`-Proven Bidirectional Lenses:** Instead of leaking untyped unknown blobs between `Version 1` and `Version 2` plugins, concurrent versions interoperate through `.smt2`-verified **Bidirectional Lenses** (`PutGet`, `GetPut`, `PutPut`, and `Total Closed Validity`) and pure **Cross-Domain Projections**.
- **AST-Derived Shannon Bit-Capacity Taint (`0` Manual Labels):** `open-contract-verifier` computes exact Shannon bit capacities ($\sum \log_2 |D_f|$) straight from parsed `.asn` ASTs and proves multi-hop information-flow isolation across **all bidirectional edges** under 100% worst-case black-box compromise, alongside synchronous RPC DAG deadlock freedom, Liskov swappability, and `L2 -> L1 -> L0` Compositional Zoom Refinement.
- **Computational Law (`check-legal`):** Verifies the **Open-Research Reciprocity & Anti-Enclosure Bilateral Contract** in `ISO SMT-LIB v2` (`L0` open-researcher safe harbor `SAT`, `L1`–`L6` zero contradictions & zero corporate/subsidiary/distillation loopholes `UNSAT`, **`L7` single-clause ablation proving `0` dead clauses**, and `L8` deterministic compilation to `LEGAL_CONTRACT.md`, `robots.txt`, `ai.txt`, `/.well-known/tdmrep.json`, `HTTP 451` firewalls, and Git CI guards).

---

## Quickstart (CLI, Python API & GitHub Action)

### 1. Install & Run Full Verification Suite

```bash
python3 -m pip install -e ".[development]"

# Run positive + adversarial negative pytest suite
pytest -v

# Execute all 6 formal contract sub-gates (G_CONTRACT.1 .. G_CONTRACT.6)
open-contract-verifier check-all \
  --contracts-dir contracts \
  --diagrams-dir docs/architecture \
  --check-diagrams
```

### 2. Individual Subcommands for Architects, Plugin Authors & Legal Adopters

```bash
# 1. Compile closed .asn -> .smt2, kill boundary mutants, and test Canonical Bijection
open-contract-verifier check-contracts \
  --asn1 contracts/MainframeClosedSystemContracts.asn \
  --emit-smt2 /tmp/compiled_contracts.smt2

# 2. Prove Bidirectional Version Lenses (PutGet, GetPut, PutPut, Total Validity)
open-contract-verifier check-lenses \
  --smt2 contracts/lenses/GroceryV1ToV2Lens.smt2 \
         contracts/lenses/ApplicationToDeadlineProjection.smt2

# 3. Prove 35-node bidirectional black-box topology, deadlock DAG, and state machines
open-contract-verifier check-topology \
  --asn1 contracts/MainframeClosedSystemContracts.asn \
  --topology contracts/system_topology_35_nodes.xml \
  --theories contracts/theories/*.smt2

# 4. Self-service third-party plugin manifest & contract audit (0 DATABASE_URL, WCAG 2.2)
open-contract-verifier check-plugin \
  --manifest contracts/plugins/sample_grocery_version1_plugin.xml \
  --asn1 contracts/MainframeClosedSystemContracts.asn \
  --lenses contracts/lenses/GroceryV1ToV2Lens.smt2

# 5. Verify customized legal contract overlay (new subsidiaries / labs) & compile HTTP 451 rules
open-contract-verifier check-legal \
  --core-smt2 contracts/legal/core-contract.smt2 \
  --overlay contracts/legal/banned-entities-overlay.xml \
  --output-dir /tmp/compiled-perimeter

# 6. Render multi-layer L0/L1/L2 Mermaid + WCAG 2.2 AAA SVGs + screen-reader HTML matrix
open-contract-verifier render-diagrams \
  --asn1 contracts/MainframeClosedSystemContracts.asn \
  --topology contracts/system_topology_35_nodes.xml \
  --output-dir docs/architecture
```

### 3. Reusable GitHub Action

```yaml
- uses: taoyichen/open-contract-verifier@main
  with:
    subcommand: "check-plugin --manifest plugin_manifest.xml --asn1 contracts/domain.asn"
```

---

## Multi-Layer Verified System Architecture (`Level 0 -> Level 1 -> Level 2`)

Complete auto-generated diagrams (`Mermaid`, WCAG 2.2 `<svg role="img" aria-labelledby="...">`, and standalone screen-reader HTML port-adjacency tables) live in [docs/architecture/ARCHITECTURE_DIAGRAMS.md](docs/architecture/ARCHITECTURE_DIAGRAMS.md) and [docs/architecture/accessible_port_adjacency_matrix.html](docs/architecture/accessible_port_adjacency_matrix.html).

```mermaid
flowchart LR
  IN_ASN["Closed ITU-T ASN.1 (.asn)\n0 Wildcards · Bounded Subtypes"]
  IN_XML["Declarative Topology & Plugin Manifests (.xml)\nClosed XSD 1.1"]
  IN_LAW["Deontic Legal Core (.smt2)\n+ Banned-Entity Overlay (.xml)"]

  COMPILER["closed_contract_compiler.py\nASN.1 -> SMT-LIB v2 + AST Shannon Bits\n+ CanonicalBijectionCodec"]
  LENS["bidirectional_lens_prover.py\nPremise SAT + PutGet/GetPut/PutPut UNSAT"]
  TOPO["hierarchical_topology_prover.py\n35-Node Bidirectional Z3 Taint · Deadlock DAG\nLiskov Swappability · L2->L1 Zoom"]
  LEGAL["deontic_legal_prover_and_compiler.py\nL0..L8 Proofs + Clause-Ablation Necessity\n+ HTTP 451 / W3C TDM / Git Guards"]
  DIAG["accessible_diagram_renderer.py\nL0/L1/L2 Mermaid + WCAG 2.2 SVG + HTML Table"]

  IN_ASN --> COMPILER --> TOPO --> DIAG
  IN_XML --> TOPO
  COMPILER --> LENS
  IN_LAW --> LEGAL
```

---

## Accessibility, Security & Bilateral Legal Terms

- **Accessibility (`WCAG 2.2 AA/AAA`):** See [ACCESSIBILITY.md](ACCESSIBILITY.md).
- **Security & Closed-Contract Soundness:** See [SECURITY.md](SECURITY.md).
- **Governing Bilateral Contract:** Governed by the **Open-Research Reciprocity and Anti-Enclosure Bilateral Contract (Version 1.0)** in [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md) (`LICENSE`).
