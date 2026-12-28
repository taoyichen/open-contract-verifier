# Security Policy & Closed-Contract Soundness Model

## 1. Threat Model & Security Invariants

`open-contract-verifier` treats every component in a distributed system as an **opaque, potentially adversarial black box** (`0` trust in internal shell scripts or `unset` commands) and enforces security exclusively at **closed contract boundaries**:

1. **Zero Open Wildcards (`Law 1`):**
   - Rejects any `ITU-T ASN.1` extension marker (`...`, `[[...]]`), optional untyped hole, unbounded `INTEGER`/`UTF8String`/`OCTET STRING`, or `W3C XSD 1.1` `<xs:openContent>` / `<xs:any>` / `<xs:anyAttribute>`.
   - Runtime boundary ports MUST decode via `CanonicalBijectionCodec.decode_with_canonical_bijection`, enforcing exact field-set equality and `encode(decode(wire_bytes)) == wire_bytes` so trailing covert bytes after `DER`/`UPER` packets and undeclared `XER`/`JER` keys are rejected `100%` of the time.
2. **AST-Derived Shannon Bit-Capacity Taint (`Zero Human Edge Tags`):**
   - Covert-channel capacity ($\sum \log_2 |D_f|$) is computed automatically from parsed `.asn` Abstract Syntax Trees. Every unencrypted wire with $\ge 128.0$ Shannon bits automatically propagates every reachable bearer secret in the Microsoft `Z3` fixed-point model across **both** request and synchronous RPC response directions.
3. **Dual Non-Vacuity (`SAT`) + Mutant/Counterexample (`UNSAT`) Verification:**
   - Every `.asn` type is proven satisfiable (`SAT`) and tested against out-of-bounds mutants (`UNSAT`).
   - Every `.smt2` Bidirectional Lens, Projection, State Machine, and Deontic Legal Contract is checked for **Premise Non-Vacuity (`SAT`)** before proving **`0` Counterexamples (`UNSAT`)**, preventing contradictory premises from passing vacuously.

## 2. Reporting a Vulnerability or Soundness Escape

If you discover a parser differential, soundness escape, vacuous proof acceptance, or covert-channel bypass in `open-contract-verifier`:
1. Open a GitHub Security Advisory on this repository with a minimal reproducing `.asn`, `.xml`, or `.smt2` input.
2. Do **not** include live credentials, private keys, or personal infrastructure identifiers in reproduction fixtures.
