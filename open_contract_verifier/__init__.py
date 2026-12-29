"""Formal closed-contract compiler, Microsoft Z3 black-box topology & Deontic legal prover, and accessible diagram emitter."""

from open_contract_verifier.accessible_diagram_renderer import (
    render_accessible_architecture_diagrams,
)
from open_contract_verifier.bidirectional_lens_prover import (
    verify_bidirectional_lenses_and_projections,
    verify_smtlib2_proof_module,
)
from open_contract_verifier.closed_contract_compiler import (
    CanonicalBijectionCodec,
    ClosedContractViolationError,
    compile_closed_asn1_specification,
    verify_canonical_bijection_adversarial_suite,
    verify_closed_xml_schema_without_wildcards,
)
from open_contract_verifier.deontic_legal_prover_and_compiler import (
    verify_and_compile_deontic_legal_perimeter,
)
from open_contract_verifier.hierarchical_topology_prover import (
    verify_hierarchical_black_box_topology,
    verify_plugin_ecosystem_private_state_disjointness,
    verify_plugin_manifest_and_contracts,
)
from open_contract_verifier.publish_readiness_auditor import (
    verify_publish_readiness_and_charter_compliance,
)

__all__ = [
    "CanonicalBijectionCodec",
    "ClosedContractViolationError",
    "compile_closed_asn1_specification",
    "render_accessible_architecture_diagrams",
    "verify_and_compile_deontic_legal_perimeter",
    "verify_bidirectional_lenses_and_projections",
    "verify_canonical_bijection_adversarial_suite",
    "verify_closed_xml_schema_without_wildcards",
    "verify_hierarchical_black_box_topology",
    "verify_plugin_ecosystem_private_state_disjointness",
    "verify_plugin_manifest_and_contracts",
    "verify_publish_readiness_and_charter_compliance",
    "verify_smtlib2_proof_module",
]
