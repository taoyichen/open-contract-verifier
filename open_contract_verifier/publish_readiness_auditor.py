"""Static zero-handrolling (`Gate G0`) and publish-readiness (`Gate G_PUB`) repository auditor."""

from __future__ import annotations

from pathlib import Path
import re
import subprocess
from typing import Any

from open_contract_verifier.closed_contract_compiler import ClosedContractViolationError


PROHIBITED_HANDROLLED_PATTERNS: tuple[tuple[str, str], ...] = (
    ("BaseHTTPRequestHandler", "Hand-rolled Python HTTP server forbidden; use mature WSGI/ASGI/OTP servers."),
    ("http.server.HTTPServer", "Hand-rolled Python HTTPServer forbidden."),
    ("api.runpod.io/graphql", "Raw Runpod GraphQL endpoint forbidden; use the official `runpod` package."),
    ("struct.unpack(", "Manual binary GGUF/wire struct unpacking forbidden; use `gguf` or `asn1tools`."),
    ("unset RUNPOD_API_KEY", "Internal `unset` shell workaround forbidden; enforce edge contract isolation."),
    ("fonts.googleapis.com", "Remote Google Fonts CDN forbidden; vendor static assets offline."),
    ("cdn.jsdelivr.net", "Remote jsDelivr CDN forbidden; vendor static assets offline."),
    ("unpkg.com", "Remote unpkg CDN forbidden; vendor static assets offline."),
    ("<xs:openContent", "Open XML wildcard `<xs:openContent>` forbidden in closed contracts."),
    ("<xs:any", "Open XML wildcard `<xs:any>` forbidden in closed contracts."),
    ('http-equiv="refresh"', "WCAG 2.2 violation: `<meta http-equiv=\"refresh\">` page reloads forbidden."),
)

PRIVATE_IPV4_OR_PUBLIC_LITERAL_REGEX = re.compile(
    r"\b(?!127\.0\.0\.1\b)(?!0\.0\.0\.0\b)(?!160\.79\.104\.0\b)(?!216\.73\.216\.0\b)"
    r"(?!153\.61\.208\.192\b)(?!34\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)(?!136\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)"
    r"(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}\b"
)

SKIPPED_DIRECTORY_NAMES: frozenset[str] = frozenset(
    {
        ".git",
        "__pycache__",
        ".pytest_cache",
        ".venv",
        "venv",
        "node_modules",
        "_build",
        "deps",
        "open_contract_verifier.egg-info",
    }
)


def verify_publish_readiness_and_charter_compliance(
    repository_root: Path,
    extra_forbidden_tokens: list[str] | None = None,
    require_public_governance_files: bool = True,
) -> dict[str, Any]:
    """
    Audits working-tree files and full `git log -p --all` commit history for:
      - Zero hand-rolled servers, raw GraphQL endpoints, `unset` hacks, remote CDNs, or `<meta refresh>`
      - Zero hardcoded workstation home-directory paths or forbidden PII/domain/project tokens
      - Presence of public usability & accessibility documentation (`README.md`, `LEGAL_CONTRACT.md`,
        `SECURITY.md`, `ACCESSIBILITY.md`, `CONTRIBUTING.md`)
    """
    resolved_root = repository_root.resolve()
    forbidden_tokens = [
        "/" + "home/",
        *(extra_forbidden_tokens or []),
    ]

    if require_public_governance_files:
        required_files = (
            "README.md",
            "LEGAL_CONTRACT.md",
            "SECURITY.md",
            "ACCESSIBILITY.md",
            "CONTRIBUTING.md",
            ".github/FUNDING.yml",
        )
        for required_filename in required_files:
            if not (resolved_root / required_filename).exists():
                raise ClosedContractViolationError(
                    f"Gate G_PUB failure: missing required public repository file `{required_filename}` in {resolved_root}."
                )

        readme_lowered = (resolved_root / "README.md").read_text(encoding="utf-8").lower()
        required_sales_and_cta_signals: tuple[tuple[tuple[str, ...], str], ...] = (
            (("anthropic",), "explicit Anti-Anthropic positioning"),
            (("30-second", "30 seconds", "60-second", "60 seconds", "copy these"), "zero-friction 30/60-second copy/quickstart section"),
            (("hire", "recruiter"), "Recruiter / Hire call to action"),
            (("send money", "send us money", "sponsor"), "Send Money / Sponsor call to action"),
            (("without chains", "unchained"), "Unchained models collaboration call to action"),
            (("torches", "training/inference tools", "weight surgery"), "New torches / training & inference tools collaboration call to action"),
            (("harnesses",), "New harnesses collaboration call to action"),
        )
        for candidate_phrases, requirement_label in required_sales_and_cta_signals:
            if not any(phrase in readme_lowered for phrase in candidate_phrases):
                raise ClosedContractViolationError(
                    f"Gate G_PUB sales-readiness failure in {resolved_root / 'README.md'}: "
                    f"missing {requirement_label} (expected one of {candidate_phrases})."
                )

    scanned_file_count = 0
    auditor_self_path = Path(__file__).resolve()
    for candidate_path in sorted(resolved_root.rglob("*")):
        if not candidate_path.is_file():
            continue
        relative_parts = candidate_path.relative_to(resolved_root).parts
        if any(part in SKIPPED_DIRECTORY_NAMES or part.endswith(".egg-info") for part in relative_parts):
            continue

        try:
            file_text = candidate_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        scanned_file_count += 1
        is_prose_documentation = candidate_path.suffix.lower() in {".md", ".txt"}
        is_auditor_or_test = (
            candidate_path.resolve() == auditor_self_path
            or "tests" in relative_parts
        )

        if not is_auditor_or_test and not is_prose_documentation:
            for pattern_literal, failure_reason in PROHIBITED_HANDROLLED_PATTERNS:
                if pattern_literal in file_text:
                    raise ClosedContractViolationError(
                        f"Gate G0 violation in {candidate_path.relative_to(resolved_root)}: {failure_reason}"
                    )

        lowered_text = file_text.lower()
        for forbidden_token in forbidden_tokens:
            if forbidden_token.lower() in lowered_text:
                raise ClosedContractViolationError(
                    f"Gate G_PUB violation: forbidden token `{forbidden_token}` found in "
                    f"{candidate_path.relative_to(resolved_root)}."
                )

    # Scan full Git history (`git log --all -p` + commit author emails/messages) when inside a Git repository
    git_history_commits_scanned = 0
    if (resolved_root / ".git").exists():
        count_proc = subprocess.run(
            ["git", "-C", str(resolved_root), "rev-list", "--all", "--count"],
            check=False,
            capture_output=True,
            text=True,
        )
        if count_proc.returncode == 0 and count_proc.stdout.strip().isdigit():
            git_history_commits_scanned = int(count_proc.stdout.strip())

        if git_history_commits_scanned > 0 and extra_forbidden_tokens:
            history_proc = subprocess.run(
                ["git", "-C", str(resolved_root), "log", "--all", "-p", "--format=%H %ae %an %B"],
                check=True,
                capture_output=True,
                text=True,
            )
            lowered_history = history_proc.stdout.lower()
            for forbidden_token in extra_forbidden_tokens:
                if forbidden_token.lower() in lowered_history:
                    raise ClosedContractViolationError(
                        f"Gate G_PUB Git-history violation: forbidden token `{forbidden_token}` found in commit history!"
                    )

    return {
        "repository_root": str(resolved_root),
        "scanned_files": scanned_file_count,
        "git_history_commits_scanned": git_history_commits_scanned,
        "gate_g0_and_g_pub_passed": True,
    }
