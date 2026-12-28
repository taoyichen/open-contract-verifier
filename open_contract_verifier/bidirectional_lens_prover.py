"""Native ISO SMT-LIB v2 prover for Bidirectional Version Lenses, Cross-Domain Projections, and Temporal State Theories."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import z3

from open_contract_verifier.closed_contract_compiler import ClosedContractViolationError


NEGATED_CONJECTURE_MARKER = ";; [NEGATED_CONJECTURE_BEGIN]"


def verify_smtlib2_proof_module(smtlib2_source_text: str, proof_identifier: str) -> dict[str, Any]:
    """
    Verifies an ISO SMT-LIB v2 proof module with two mandatory checks:
      1. Premise Non-Vacuity (`SAT`): All datatypes, helper functions, and premises
         prior to `;; [NEGATED_CONJECTURE_BEGIN]` MUST be satisfiable (`z3.sat`).
      2. Universal Theorem Validity (`UNSAT`): The full module asserting the negation
         of the target law(s) MUST have zero counterexamples (`z3.unsat`).
    """
    if NEGATED_CONJECTURE_MARKER not in smtlib2_source_text:
        raise ClosedContractViolationError(
            f"Proof module {proof_identifier} must include `{NEGATED_CONJECTURE_MARKER}` "
            "so premise non-vacuity (`SAT`) can be independently verified."
        )

    premises_only_smt2, _ = smtlib2_source_text.split(NEGATED_CONJECTURE_MARKER, maxsplit=1)
    stripped_full_smt2 = "\n".join(
        line for line in smtlib2_source_text.splitlines() if line.strip() != "(check-sat)"
    )

    premise_solver = z3.Solver()
    premise_solver.from_string(premises_only_smt2)
    premise_result = premise_solver.check()
    if premise_result != z3.sat:
        raise ClosedContractViolationError(
            f"Vacuous/contradictory premises detected in {proof_identifier}: "
            f"premises alone returned `{premise_result}` instead of `sat`!"
        )

    conjecture_solver = z3.Solver()
    conjecture_solver.from_string(stripped_full_smt2)
    conjecture_result = conjecture_solver.check()
    if conjecture_result != z3.unsat:
        counterexample_text = str(conjecture_solver.model()) if conjecture_result == z3.sat else "unknown"
        raise ClosedContractViolationError(
            f"Counterexample found in {proof_identifier} (`{conjecture_result}`): {counterexample_text}"
        )

    return {
        "proof_identifier": proof_identifier,
        "premises_non_vacuous_sat": True,
        "negated_conjecture_status": "PROVEN_UNSAT",
    }


def verify_bidirectional_lenses_and_projections(lens_files: list[Path]) -> dict[str, Any]:
    """Verifies every registered `.smt2` Bidirectional Version Lens and Cross-Domain Projection."""
    if not lens_files:
        raise ClosedContractViolationError("At least one `.smt2` lens or projection proof file is required.")

    verified_results: list[dict[str, Any]] = []
    for lens_path in sorted(lens_files):
        smtlib2_text = lens_path.read_text(encoding="utf-8")
        verified_results.append(verify_smtlib2_proof_module(smtlib2_text, lens_path.name))

    return {
        "total_lenses_and_projections_proven": len(verified_results),
        "verified_modules": verified_results,
    }
