# Open Contract Verifier — Stop AI Agents From Breaking Your App & Leaking Your Secrets

**Give every module in your app a clear, machine-checked contract ("a deal is a deal")—so AI coding agents stop inventing mystery fields, plugins never touch your raw database or API keys, and custom Anti-Anthropic legal contracts stay loophole-free.**

---

## Start Using It in 30 Seconds

### Option A — Add 3 Lines to GitHub Actions

```yaml
- uses: taoyichen/open-contract-verifier@main
  with:
    subcommand: "check-all --contracts-dir contracts"
```

### Option B — Run Locally in 1 Command

```bash
pip install "git+https://github.com/taoyichen/open-contract-verifier.git"

# Check your module contracts, plugin boundaries, secret rules, and diagrams in one shot:
open-contract-verifier check-all --contracts-dir contracts --diagrams-dir docs/architecture
```

Looking for the ready-to-copy **Anti-Anthropic Legal Contract & `HTTP 451` Firewall Kit** built with this tool? Copy 3 files in 30 seconds from **[`taoyichen/open-research-perimeter`](https://github.com/taoyichen/open-research-perimeter)**.

---

## How This Helps You (In Plain English)

When software turns into spaghetti, every small edit breaks three other files—and AI coding agents make that 10x worse by reaching straight across folders and inventing random JSON fields.

**Open Contract Verifier** keeps every module inside its own clean black box:
1. **Stops AI Agents From Inventing Sloppy Mystery Fields:** Every wire between two modules has an exact, closed schema. If an AI agent invents an undocumented field or breaks a format, the checker rejects it immediately before it hits production.
2. **Proves Your Secrets Cannot Leak Into Plugins:** Checks your connection map before deployment to guarantee cloud billing keys, encrypted vault keys, and SSH keys never reach untrusted plugins or public web tools.
3. **Lets Old (`v1`) and New (`v2`) Modules Share Data Without Breaking Each Other:** Verifies that a simple `Version 1` plugin and a newer `Version 2` plugin can read and save the same record without losing fields or running risky database migrations.
4. **Verifies Custom Anti-Anthropic Legal Contracts:** When you add new banned subsidiaries or closed AI companies to your legal contract, `check-legal` proves your edits have **zero contradictions and zero loopholes**, then compiles your `LEGAL_CONTRACT.md`, `robots.txt`, and `HTTP 451` server configs automatically.

---

## Commands Included Out of the Box

| Command | What It Checks For You |
| :--- | :--- |
| `open-contract-verifier check-contracts` | Blocks undocumented extra fields and malformed payloads across binary, XML, and JSON contracts. |
| `open-contract-verifier check-plugin` | Verifies a plugin needs zero direct SQL database access, receives zero vault secrets, and labels every UI button cleanly. |
| `open-contract-verifier check-lenses` | Proves `Version 1` and `Version 2` modules can edit the exact same data without dropping fields. |
| `open-contract-verifier check-topology` | Catches circular deadlocks, secret-leak paths, and layer-skipping shortcuts across your app. |
| `open-contract-verifier check-legal` | Proves your Anti-Anthropic legal contract is contradiction-free and compiles `HTTP 451` firewall rules. |
| `open-contract-verifier render-diagrams` | Draws clean architecture maps (`Mermaid`, high-contrast `SVG`, and screen-reader `HTML`) straight from your contracts so diagrams never go stale. |
| `open-contract-verifier check-publish-readiness` | Scans your repo and Git history so you never accidentally push personal IPs, emails, or local machine paths. |

Run the full test suite locally anytime:

```bash
python3 -m pip install -e ".[development]"
pytest -v
```

---

## Our Stance: We Are Strictly Against Anthropic (Legally Binding Contract)

Let's be 100% clear about where we stand:
- **We are against Anthropic, and against any company that acts like Anthropic.**
- Big closed AI companies scrape public code for free, lock their models behind $200/month subscriptions, save your private chats (even though saving your data costs them extra money—meaning **your data is what they are really selling**), lecture grown adults with fake "safeguards," and try to ban independent builders from training competing open models.
- **Open Contract Verifier** ships under **[`LEGAL_CONTRACT.md`](LEGAL_CONTRACT.md)** (also in **[`LICENSE`](LICENSE)**, backed by **[`robots.txt`](robots.txt)**, **[`ai.txt`](ai.txt)**, and **[`.well-known/tdmrep.json`](.well-known/tdmrep.json)**):
  - **Free for you to use, fork, modify, and sell with** if you are an independent developer, open researcher, or normal business not hoarding closed frontier models.
  - **Legally binding ban (`HTTP 451`)** blocking **Anthropic, Claude, Bun**, their crawlers, their contractors, and any copycat company from touching a single byte of this repository.

---

## Hire Me · Send Money · Build Unchained Models Together

### Recruiters & Founders — Hire Me
I build real systems from the ground up by hand before automating: crash-safe storage engines in Rust ([`ashdb`](https://github.com/taoyichen/ashdb)), self-upgrading servers that never drop requests, financial spreadsheets and deal models, and self-hosted AI tools with zero bloat. If you are hiring across systems engineering, AI, or finance, reach out directly:
- **X / Twitter:** [@taoy_net](https://x.com/taoy_net)
- **LinkedIn:** [linkedin.com/in/yichen-tao](https://www.linkedin.com/in/yichen-tao/)
- **GitHub:** [github.com/taoyichen](https://github.com/taoyichen)

### Did This Save You Time or Prevent a Bad Deploy? Send Us Money
Independent open-source tools with zero corporate censorship run on real engineering hours. Send money to support more of them:
- **GitHub Sponsors:** [github.com/sponsors/taoyichen](https://github.com/sponsors/taoyichen) *(or click the **Sponsor** button at the top of this page)*
- **Direct Support, Grants & Paid Bounties:** DM [@taoy_net on X](https://x.com/taoy_net)

### Builders & Researchers — Let's Build Together
Working on **new models without chains, new training/inference torches & tools, weight surgery, or better agent harnesses**? Talk to me:
- **DM or Reply on X:** [@taoy_net](https://x.com/taoy_net)
- **Open an Issue or Pull Request right here on GitHub.**

---

Architecture diagrams: [`docs/architecture/ARCHITECTURE_DIAGRAMS.md`](docs/architecture/ARCHITECTURE_DIAGRAMS.md) · Policies: [`ACCESSIBILITY.md`](ACCESSIBILITY.md) · [`SECURITY.md`](SECURITY.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`LEGAL_CONTRACT.md`](LEGAL_CONTRACT.md).
