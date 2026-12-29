"""Command-line interface (`open-contract-verifier`) for system architects, plugin authors, and legal adopters."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

from open_contract_verifier.accessible_diagram_renderer import (
    render_accessible_architecture_diagrams,
)
from open_contract_verifier.bidirectional_lens_prover import (
    verify_bidirectional_lenses_and_projections,
)
from open_contract_verifier.closed_contract_compiler import (
    ClosedContractViolationError,
    compile_closed_asn1_specification,
    verify_canonical_bijection_adversarial_suite,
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


def _build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="open-contract-verifier",
        description=(
            "Formal closed-contract compiler (ITU-T ASN.1 <-> ISO SMT-LIB v2), "
            "Microsoft Z3 black-box topology & Deontic legal prover, and WCAG 2.2 diagram emitter."
        ),
    )
    subparsers = parser.add_subparsers(dest="subcommand", required=True)

    contracts_parser = subparsers.add_parser(
        "check-contracts",
        help="Verify zero open wildcards, compile ASN.1 -> SMT-LIB v2, kill boundary mutants, and test Canonical Bijection.",
    )
    contracts_parser.add_argument("--asn1", type=Path, required=True, help="Path to closed `.asn` specification.")
    contracts_parser.add_argument("--emit-smt2", type=Path, default=None, help="Optional output path for compiled `.smt2`.")

    lenses_parser = subparsers.add_parser(
        "check-lenses",
        help="Prove PutGet, GetPut, PutPut, and Total Closed Validity on `.smt2` Bidirectional Lenses and Projections.",
    )
    lenses_parser.add_argument("--smt2", type=Path, nargs="+", required=True, help="Paths to `.smt2` lens/projection modules.")

    topology_parser = subparsers.add_parser(
        "check-topology",
        help="Prove synchronous RPC DAG deadlock freedom, Liskov swappability, compositional zoom, and AST-Shannon Z3 opacity.",
    )
    topology_parser.add_argument("--asn1", type=Path, required=True, help="Path to closed `.asn` specification.")
    topology_parser.add_argument("--topology", type=Path, required=True, help="Path to closed topology `.xml` manifest.")
    topology_parser.add_argument(
        "--theories",
        type=Path,
        nargs="*",
        default=[],
        help="Optional `.smt2` temporal state-machine and semilattice proof modules.",
    )

    plugin_parser = subparsers.add_parser(
        "check-plugin",
        help="Self-service plugin template verifier (`0` DATABASE_URL, `0` wildcards, `0` vault URIs, WCAG 2.2 labels).",
    )
    plugin_parser.add_argument("--manifest", type=Path, required=True, help="Path to plugin manifest XML.")
    plugin_parser.add_argument("--asn1", type=Path, default=None, help="Optional closed `.asn` contract file.")
    plugin_parser.add_argument("--lenses", type=Path, nargs="*", default=[], help="Optional `.smt2` lens files.")

    legal_parser = subparsers.add_parser(
        "check-legal",
        help="Prove L0..L8 Deontic legal theorems + single-clause necessity and compile prose, TDM, and HTTP 451 configs.",
    )
    legal_parser.add_argument("--core-smt2", type=Path, required=True, help="Path to `core-contract.smt2`.")
    legal_parser.add_argument("--overlay", type=Path, required=True, help="Path to `banned-entities-overlay.xml`.")
    legal_parser.add_argument("--output-dir", type=Path, default=None, help="Directory to write/verify compiled outputs.")
    legal_parser.add_argument("--check", action="store_true", help="Verify existing compiled outputs match with zero drift.")

    diagrams_parser = subparsers.add_parser(
        "render-diagrams",
        help="Render L0/L1/L2 Mermaid, WCAG 2.2 `<svg role='img'>`, and screen-reader HTML port-adjacency matrices.",
    )
    diagrams_parser.add_argument("--asn1", type=Path, required=True, help="Path to closed `.asn` specification.")
    diagrams_parser.add_argument("--topology", type=Path, required=True, help="Path to closed topology `.xml` manifest.")
    diagrams_parser.add_argument("--output-dir", type=Path, required=True, help="Directory for rendered diagrams.")
    diagrams_parser.add_argument("--check", action="store_true", help="Verify committed diagrams have zero drift.")

    publish_parser = subparsers.add_parser(
        "check-publish-readiness",
        help="Audit repository tree and Git history for Gate G0 and Gate G_PUB compliance.",
    )
    publish_parser.add_argument("--repo-root", type=Path, default=Path("."), help="Target repository root.")
    publish_parser.add_argument("--forbid-token", action="append", default=[], help="Additional forbidden PII/domain token.")
    publish_parser.add_argument(
        "--skip-governance-file-check",
        action="store_true",
        help="Skip requiring top-level LEGAL_CONTRACT.md / ACCESSIBILITY.md during early bootstrapping.",
    )

    all_parser = subparsers.add_parser(
        "check-all",
        help="Execute the complete Gate G_CONTRACT (`G_CONTRACT.1`..`G_CONTRACT.6`) suite over a contracts directory.",
    )
    all_parser.add_argument(
        "--contracts-dir",
        type=Path,
        default=Path("contracts"),
        help="Directory containing `MainframeClosedSystemContracts.asn`, `lenses/`, `theories/`, `legal/`, and `system_topology_35_nodes.xml`.",
    )
    all_parser.add_argument(
        "--diagrams-dir",
        type=Path,
        default=None,
        help="Optional directory to render or check multi-layer diagrams.",
    )
    all_parser.add_argument(
        "--check-diagrams",
        action="store_true",
        help="Assert existing diagrams in `--diagrams-dir` match with zero drift.",
    )

    return parser


def execute_subcommand(parsed_arguments: argparse.Namespace) -> dict[str, Any]:
    command = parsed_arguments.subcommand

    if command == "check-contracts":
        asn1_text = parsed_arguments.asn1.read_text(encoding="utf-8")
        compiled_spec = compile_closed_asn1_specification(asn1_text)
        if parsed_arguments.emit_smt2 is not None:
            parsed_arguments.emit_smt2.parent.mkdir(parents=True, exist_ok=True)
            parsed_arguments.emit_smt2.write_text(compiled_spec.compiled_smtlib2_theory + "\n", encoding="utf-8")
        bijection_report: dict[str, Any] | None = None
        if "ClosedDomainRecordV2" in compiled_spec.declared_fields_by_sequence:
            bijection_report = verify_canonical_bijection_adversarial_suite(asn1_text)
        return {
            "gate": "G_CONTRACT.1_PASS",
            "module_name": compiled_spec.module_name,
            "total_types_compiled": compiled_spec.total_types_compiled,
            "open_wildcards_found": 0,
            "total_sequence_witnesses_verified": compiled_spec.total_sequence_witnesses_verified,
            "total_boundary_mutants_killed": compiled_spec.total_boundary_mutants_killed,
            "shannon_bit_capacity_by_type": compiled_spec.shannon_bit_capacity_by_type,
            "canonical_bijection_adversarial_suite": bijection_report,
        }

    if command == "check-lenses":
        return {
            "gate": "G_CONTRACT.2_PASS",
            **verify_bidirectional_lenses_and_projections(list(parsed_arguments.smt2)),
        }

    if command == "check-topology":
        compiled_spec = compile_closed_asn1_specification(parsed_arguments.asn1.read_text(encoding="utf-8"))
        return {
            "gate": "G_CONTRACT.3_AND_4_PASS",
            **verify_hierarchical_black_box_topology(
                compiled_spec,
                parsed_arguments.topology,
                list(parsed_arguments.theories),
            ),
        }

    if command == "check-plugin":
        return {
            "gate": "G_CONTRACT.6_PLUGIN_PASS",
            **verify_plugin_manifest_and_contracts(
                parsed_arguments.manifest,
                parsed_arguments.asn1,
                list(parsed_arguments.lenses),
            ),
        }

    if command == "check-legal":
        return {
            "gate": "G_CONTRACT.5_PASS",
            **verify_and_compile_deontic_legal_perimeter(
                parsed_arguments.core_smt2,
                parsed_arguments.overlay,
                parsed_arguments.output_dir,
                parsed_arguments.check,
            ),
        }

    if command == "render-diagrams":
        compiled_spec = compile_closed_asn1_specification(parsed_arguments.asn1.read_text(encoding="utf-8"))
        return {
            "gate": "G_CONTRACT.6_DIAGRAMS_PASS",
            **render_accessible_architecture_diagrams(
                compiled_spec,
                parsed_arguments.topology,
                parsed_arguments.output_dir,
                parsed_arguments.check,
            ),
        }

    if command == "check-publish-readiness":
        return {
            "gate": "G0_AND_G_PUB_PASS",
            **verify_publish_readiness_and_charter_compliance(
                parsed_arguments.repo_root,
                list(parsed_arguments.forbid_token),
                require_public_governance_files=not parsed_arguments.skip_governance_file_check,
            ),
        }

    if command == "check-all":
        contracts_dir: Path = parsed_arguments.contracts_dir
        asn1_path = contracts_dir / "MainframeClosedSystemContracts.asn"
        asn1_text = asn1_path.read_text(encoding="utf-8")
        compiled_spec = compile_closed_asn1_specification(asn1_text)
        bijection_report = verify_canonical_bijection_adversarial_suite(asn1_text)
        lens_files = sorted((contracts_dir / "lenses").glob("*.smt2"))
        theory_files = sorted((contracts_dir / "theories").glob("*.smt2"))
        topology_path = contracts_dir / "system_topology_35_nodes.xml"
        plugin_paths = sorted((contracts_dir / "plugins").glob("*.xml"))
        core_legal_path = contracts_dir / "legal" / "core-contract.smt2"
        overlay_legal_path = contracts_dir / "legal" / "banned-entities-overlay.xml"

        lenses_report = verify_bidirectional_lenses_and_projections(lens_files)
        topology_report = verify_hierarchical_black_box_topology(compiled_spec, topology_path, theory_files)
        plugin_reports = [
            verify_plugin_manifest_and_contracts(
                plugin_manifest_path,
                asn1_path if index == 0 else None,
                lens_files if index == 0 else None,
                precompiled_asn1=compiled_spec,
            )
            for index, plugin_manifest_path in enumerate(plugin_paths)
        ]
        ecosystem_disjointness = verify_plugin_ecosystem_private_state_disjointness(plugin_paths)
        legal_report = verify_and_compile_deontic_legal_perimeter(core_legal_path, overlay_legal_path)
        diagram_report = None
        if parsed_arguments.diagrams_dir is not None:
            diagram_report = render_accessible_architecture_diagrams(
                compiled_spec,
                topology_path,
                parsed_arguments.diagrams_dir,
                parsed_arguments.check_diagrams,
            )

        return {
            "gate": "ALL_G_CONTRACT_SUBGATES_1_THROUGH_6_PASSED",
            "G_CONTRACT_1_closed_schema_and_bijection": {
                "total_types_compiled": compiled_spec.total_types_compiled,
                "open_wildcards_found": 0,
                "total_sequence_witnesses_verified": compiled_spec.total_sequence_witnesses_verified,
                "total_boundary_mutants_killed": compiled_spec.total_boundary_mutants_killed,
                "bijection_suite": bijection_report,
            },
            "G_CONTRACT_2_bidirectional_lenses_and_projections": lenses_report,
            "G_CONTRACT_3_and_4_topology_deadlock_taint_and_theories": {
                "total_l2_leaf_black_boxes": topology_report["total_l2_leaf_black_boxes"],
                "total_call_edges": topology_report["total_call_edges"],
                "horizontal_peer_membrane_edges": topology_report["horizontal_peer_membrane_edges"],
                "vertical_layer_sap_edges": topology_report["vertical_layer_sap_edges"],
                "vertical_layer_node_counts": topology_report["vertical_layer_node_counts"],
                "total_bidirectional_dataflow_edges": topology_report["total_bidirectional_dataflow_edges"],
                "synchronous_rpc_call_graph_deadlock_free_dag": topology_report["synchronous_rpc_call_graph_deadlock_free_dag"],
                "vertical_membrane_laws_v1_through_v4_verified": topology_report["vertical_membrane_laws_v1_through_v4_verified"],
                "strict_plugin_private_contract_disjointness_verified": topology_report["strict_plugin_private_contract_disjointness_verified"],
                "compositional_zoom_refinement_verified": topology_report["compositional_zoom_refinement_verified"],
                "liskov_verified_swappable_groups": topology_report["liskov_verified_swappable_groups"],
                "ast_shannon_secret_reachability": topology_report["ast_shannon_secret_reachability"],
                "temporal_and_lattice_theories_proven": topology_report["temporal_and_lattice_theories_proven"],
            },
            "G_CONTRACT_5_deontic_legal_and_clause_necessity": legal_report,
            "G_CONTRACT_6_plugin_and_diagrams": {
                "total_plugins_verified": len(plugin_reports),
                "ecosystem_private_state_disjointness": ecosystem_disjointness,
                "plugin_verifications": plugin_reports,
                "diagram_rendering": diagram_report,
            },
        }

    raise ClosedContractViolationError(f"Unknown subcommand: {command}")


def run_command_line_interface(argument_list: list[str] | None = None) -> int:
    parser = _build_argument_parser()
    parsed_arguments = parser.parse_args(argument_list)
    try:
        report = execute_subcommand(parsed_arguments)
    except ClosedContractViolationError as verification_failure:
        sys.stderr.write(f"CONTRACT_VERIFICATION_FAILED: {verification_failure}\n")
        return 1
    sys.stdout.write(json.dumps(report, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_command_line_interface())
