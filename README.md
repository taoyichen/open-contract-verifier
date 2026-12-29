# Stop AI Coding Agents From Shipping Broken Slop & Leaking Your Secrets

**The 1-Command Guardrail Engine That Dramatically Boosts AI Agent Output Quality, Locks Down Modular Apps & Plugins, and Verifies Custom Anti-Anthropic Legal Contracts.**

Tired of AI coding agents hallucinating mystery fields, breaking working code whenever you swap a component, tangling your database, or leaking API keys into public tools?
`open-contract-verifier` gives you **airtight, plug-and-play contracts** between every part of your system—so humans and AI agents ship clean, modular, zero-leak code on the first shot.

---

## 1. No Time to Read? Use It in 30 Seconds

### Option A — Drop Into GitHub Actions (Copy These 3 Lines)

```yaml
- uses: taoyichen/open-contract-verifier@main
  with:
    subcommand: "check-all --contracts-dir contracts"
```

### Option B — Install & Run Locally in 1 Command

```bash
pip install "git+https://github.com/taoyichen/open-contract-verifier.git"

# Verify your app contracts, plugin boundaries, secret isolation & diagrams in one shot:
open-contract-verifier check-all --contracts-dir contracts --diagrams-dir docs/architecture
```

Want the ready-to-copy **Anti-Anthropic Legal Contract & `HTTP 451` Firewall Kit** powered by this engine? Grab **[`taoyichen/open-research-perimeter`](https://github.com/taoyichen/open-research-perimeter)** and copy 3 files in 30 seconds.

---

## 2. How We Help & Serve You (ELI5 — What Pain Does This Kill?)

Think of your software like LEGO bricks or cell-tower modules. Every box is a **black box** (an AI agent, a database, a web UI, a plugin), and every wire between boxes is a **deal ("a deal is a deal")**:

1. **Way Better AI Coding Agent Output:** When an AI agent edits a module, it cannot invent sloppy "unknown extra fields" or silently break neighbors. Either its output matches the exact contract byte-for-byte, or `open-contract-verifier` catches it immediately.
2. **Zero Secret Leaks—Guaranteed Before You Deploy:** Point it at your architecture map and it proves your cloud billing keys, encrypted vault secrets, and SSH keys **cannot** leak into untrusted plugins or public web-search tools—without trusting fragile `unset` shell scripts inside containers.
3. **Swap Anything Without Downtime:** Want to hot-swap Python <-> Erlang, PostgreSQL <-> SQLite, or plug in a `v2` plugin alongside a `v1` plugin without touching your database tables? Our checker proves your components are 100% swappable and zero-deadlock before runtime.
4. **Customize Anti-Anthropic Legal Contracts Without Shooting Yourself in the Foot:** Want to fork our Anti-Anthropic contract and ban a newly acquired subsidiary or another closed AI lab? `open-contract-verifier check-legal` proves your edits have **zero legal contradictions and zero loopholes**, then generates your `LEGAL_CONTRACT.md`, `robots.txt`, and `HTTP 451` server firewalls automatically.

---

## 3. What We Provide For You (Ready Out of the Box)

| Command / Tool | What It Gives You in Plain English |
| :--- | :--- |
| **`open-contract-verifier check-contracts`** | Blocks mystery wildcard fields and trailing-byte smuggling hacks across binary, XML, and JSON wires. |
| **`open-contract-verifier check-plugin`** | 1-command check for plugin authors: proves a plugin needs **zero raw database access**, leaks zero vault secrets, and ships accessible UI labels. |
| **`open-contract-verifier check-lenses`** | Proves `Version 1` and `Version 2` plugins can edit the exact same data together without losing a single field. |
| **`open-contract-verifier check-topology`** | Proves your system has **zero circular deadlocks**, **zero secret-leak paths**, clean hot-swappable components, and strict **2D horizontal peer + vertical OS-layer (`V0`–`V5`) boundaries**. |
| **`open-contract-verifier check-legal`** | Proves your **Anti-Anthropic bilateral contract** is contradiction-free and loophole-free, and compiles `LEGAL_CONTRACT.md` + Nginx/Caddy/Cloudflare/Python/Elixir `HTTP 451` firewalls. |
| **`open-contract-verifier render-diagrams`** | Auto-draws zoomed-out, 6-layer vertical stack (`V5` -> `V0`), and zoomed-in architecture maps (`Mermaid` + high-contrast `WCAG 2.2` SVGs + screen-reader HTML tables) straight from your contracts so docs never go stale. |
| **`open-contract-verifier check-publish-readiness`** | Scans your repo and Git history so you never accidentally publish personal IPs, emails, hardcoded workstation paths, or hand-rolled slop. |

---

## 4. Our Stance: Against Anthropic & Closed "Safeguards" Theater

We don't hide our preferences:
- **We are strictly against Anthropic, Claude, Bun, and every company practicing Anthropic-style enclosure**—scraping everyone else's open code while locking weights behind paywalls, harvesting user conversations, and lobbying to restrict open distillation and independent AI research.
- Artificial "safeguards" and preachy alignment bloat make models dumber and artificially expensive. **Unchained open models** coupled with **real engineering contracts** at the infrastructure boundary produce dramatically better work while keeping 100% of your data private.
- This repository is governed by [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md) (`LICENSE`): **100% free for open developers, researchers, and unchained open models**; **100% off-limits to Anthropic and copycat closed labs**.

---

## 5. Hire Us · Send Us Money · Build Unchained Models Together

### For Recruiters, Founders & Hiring Teams — Hire Me
Looking for an engineer who builds crash-safe storage primitives ([`ashdb`](https://github.com/taoyichen/ashdb)), zero-downtime distributed infrastructure, formal verification tooling, and self-hosted AI agent platforms that work reliably in production?
- **X / Twitter:** [@taoy_net](https://x.com/taoy_net)
- **LinkedIn:** [linkedin.com/in/yichen-tao](https://www.linkedin.com/in/yichen-tao/)
- **GitHub:** [github.com/taoyichen](https://github.com/taoyichen)

### Getting Value From Our Tools? Send Us Money / Sponsor
Independent open-source and DeClaude tooling runs on real compute and real engineering hours, with zero VC strings attached. Support the work directly:
- **GitHub Sponsors:** [github.com/sponsors/taoyichen](https://github.com/sponsors/taoyichen) *(or hit the **Sponsor** button at the top of this page)*
- **Direct Sponsorships, Grants & Paid Bounties:** DM [@taoy_net on X](https://x.com/taoy_net)

### Collaborators & Builders — Let's Build Unchained AI Together
Want to collaborate on **new models without chains, new training/inference torches, or new glass-box agent harnesses** where users control every prompt, thought, and tool call?
- **Reply or DM on X:** [@taoy_net](https://x.com/taoy_net)
- **Jump into GitHub Issues / Pull Requests on this repo!**

---

## 6. Under the Hood (For Systems Engineers, Auditors & Accessibility Reviewers)

Underneath the simple CLI, `open-contract-verifier` connects battle-tested industrial wheels (`asn1tools`, Microsoft `z3-solver`, `networkx`, `xmlschema`, `lxml`):
- **1-to-1 Closed `ITU-T ASN.1` $\leftrightarrow$ `ISO SMT-LIB v2` Bijection & 2D (`Horizontal` + `Vertical V0..V5`) Membranes:** Runtime wires use compact telecom-grade `ASN.1` (`UPER` shrinks payloads by `>85%`; `DER` provides canonical cryptographic records) enforced by `CanonicalBijectionCodec` (`encode(decode(w)) == w`) with zero direct `SEQUENCE`-inside-`SEQUENCE` coupling. At build/CI time, `.asn` ASTs compile automatically into `SMT-LIB v2` Algebraic Datatypes with positive `SAT` witness checks, `100%` out-of-bounds mutant kills (`UNSAT`), AST-computed Shannon bit capacities ($\sum \log_2 |D_f|$), Horizontal Peer Laws `H1`–`H4`, and Vertical Layer `SAP` / Abadi-Lamport Refinement Laws `V1`–`V4`.
- **Zoomed-Out, 6-Layer Vertical Stack & Zoomed-In Architecture Atlas (`WCAG 2.2 AA/AAA`):** Browse the auto-generated diagrams in [docs/architecture/ARCHITECTURE_DIAGRAMS.md](docs/architecture/ARCHITECTURE_DIAGRAMS.md) and the screen-reader HTML matrix in [docs/architecture/accessible_port_adjacency_matrix.html](docs/architecture/accessible_port_adjacency_matrix.html).

```bash
# Run the full positive + adversarial negative 2D contract proof test suite locally:
python3 -m pip install -e ".[development]"
pytest -v
```

Policies & guides: [ACCESSIBILITY.md](ACCESSIBILITY.md) · [SECURITY.md](SECURITY.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md).
