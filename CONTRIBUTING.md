# Contributing to `open-contract-verifier`

Contributions from open researchers, formal-methods engineers, plugin authors, and accessibility advocates are welcome under the repository's [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md).

## Engineering & Verification Rules

1. **Full-Word Self-Explanatory Identifiers:**
   - Write complete words for all modules, classes, functions, parameters, `.asn` fields, and `.smt2` symbols. Avoid cryptic abbreviations or single-letter identifiers.
2. **Mature Upstream Packages Only:**
   - Build strictly on `asn1tools`, `z3-solver`, `networkx`, `xmlschema`, and `lxml`. Never hand-roll custom binary codecs, custom XML/ASN.1 parsers, or ad-hoc solver loops.
3. **Mandatory Dual Verification Before Submitting Changes:**
   ```bash
   python3 -m pip install -e ".[development]"
   pytest -v
   open-contract-verifier check-all \
     --contracts-dir contracts \
     --diagrams-dir docs/architecture \
     --check-diagrams
   open-contract-verifier check-publish-readiness --repo-root .
   ```
4. **Zero Secrets, Zero Personal Metadata & Full `WCAG 2.2` Parity:**
   - Every pull request runs `pytest`, `check-all`, `check-publish-readiness`, the `open-research-perimeter` Git guard, and `gitleaks`.
