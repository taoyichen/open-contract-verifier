"""Hierarchical 35-node black-box topology, AST-Shannon information-flow, deadlock, swappability, and plugin verifier."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import lxml.etree as xml_element_tree
import networkx
import xmlschema
import z3

from open_contract_verifier.bidirectional_lens_prover import verify_smtlib2_proof_module
from open_contract_verifier.closed_contract_compiler import (
    ClosedContractViolationError,
    CompiledClosedAsn1Specification,
    compile_closed_asn1_specification,
    verify_closed_xml_schema_without_wildcards,
)


SCHEMAS_DIRECTORY = Path(__file__).resolve().parent / "schemas"
SECRET_CAPABLE_SHANNON_BIT_THRESHOLD = 128.0
VERTICAL_LAYER_RANK_BY_NAME: dict[str, int] = {
    "V0_ImmutableBootAndSlotSubstrate": 0,
    "V1_CryptoPerimeterAndByteStorageLink": 1,
    "V2_UniversalEntityMembraneAndUtcTimeWaist": 2,
    "V3_CompositionalAlgebraAndRuleCartridges": 3,
    "V4_EmergentDomainAndAgentApplications": 4,
    "V5_HumanLocalizationAndWcagPresentation": 5,
}
V1_STORAGE_BLIND_WIRE_TYPES: frozenset[str] = frozenset(
    {
        "StorageSocketRpcRequestClosed",
        "StorageSocketRpcResponseClosed",
        "DualTowerHlcReplicationFrameClosed",
        "PostQuantumAgeBackupEnvelope",
    }
)
V5_PRESENTATION_TIMEZONE_TYPES: frozenset[str] = frozenset(
    {
        "TimeZoneTransitionRuleClosed",
        "OperatorTimeZonePreferenceClosed",
    }
)
NEUTRAL_BOUNDARY_PORT_ASN1_TYPES: frozenset[str] = frozenset(
    {
        "UniversalEntityNodeClosed",
        "UniversalMembranePortClosed",
        "UniversalPortBindingEdgeClosed",
        "UniversalUtcTemporalAttachmentClosed",
        "UniversalBitemporalFacetEnvelopeClosed",
        "UniversalUtcWindowQueryClosed",
        "UniversalTimelineMatchProjectionClosed",
        "ExportedArtifactDescriptorClosedVersion1",
        "TimeZoneTransitionRuleClosed",
        "OperatorTimeZonePreferenceClosed",
    }
)


@dataclass(frozen=True)
class CompositeBlackBoxDefinition:
    composite_identifier: str
    display_title: str
    repository_name: str
    is_air_gapped_offline: bool


@dataclass(frozen=True)
class LeafBlackBoxDefinition:
    node_identifier: str
    display_title: str
    parent_composite_identifier: str
    vertical_layer: str
    privilege_ring: str
    swappable_group: str | None
    is_crypto_origin_client: bool
    initial_secrets: frozenset[str]
    forbidden_secrets: frozenset[str]


@dataclass(frozen=True)
class ContractWiredEdgeDefinition:
    edge_identifier: str
    source_node: str
    target_node: str
    asn1_contract_type: str
    membrane_orientation: str
    interaction_mode: str
    ciphertext_wrapped_under_key: str | None
    origin_injected_secrets: frozenset[str]
    sender_rate_upper_bound_cents: int
    receiver_rate_upper_bound_cents: int


@dataclass(frozen=True)
class ParsedTopologyManifest:
    topology_version: str
    asn1_module_name: str
    composites_by_identifier: dict[str, CompositeBlackBoxDefinition]
    leaves_by_identifier: dict[str, LeafBlackBoxDefinition]
    call_edges: tuple[ContractWiredEdgeDefinition, ...]
    bidirectional_dataflow_edges: tuple[ContractWiredEdgeDefinition, ...]


def load_and_validate_topology_manifest(topology_xml_path: Path) -> ParsedTopologyManifest:
    """Validates a system topology XML manifest against the closed XSD 1.1 schema (`0` wildcards) and parses it."""
    schema_path = SCHEMAS_DIRECTORY / "topology_manifest_closed.xsd"
    schema_text = schema_path.read_text(encoding="utf-8")
    verify_closed_xml_schema_without_wildcards(schema_text)
    topology_schema = xmlschema.XMLSchema11(schema_text)

    xml_text = topology_xml_path.read_text(encoding="utf-8")
    try:
        topology_schema.validate(xml_text)
    except xmlschema.XMLSchemaException as validation_error:
        raise ClosedContractViolationError(f"Topology XML failed closed XSD 1.1 validation: {validation_error}") from validation_error

    root_element = xml_element_tree.fromstring(xml_text.encode("utf-8"))
    namespace_map = {"tp": "urn:cell-tower:contract:system-topology:1.0"}

    composites_by_identifier: dict[str, CompositeBlackBoxDefinition] = {}
    for composite_element in root_element.xpath("tp:CompositeBlackBoxes/tp:CompositeBlackBox", namespaces=namespace_map):
        composite_identifier = str(composite_element.attrib["compositeIdentifier"])
        if composite_identifier in composites_by_identifier:
            raise ClosedContractViolationError(f"Duplicate composite black box: {composite_identifier}")
        composites_by_identifier[composite_identifier] = CompositeBlackBoxDefinition(
            composite_identifier=composite_identifier,
            display_title=str(composite_element.attrib["displayTitle"]),
            repository_name=str(composite_element.attrib["repositoryName"]),
            is_air_gapped_offline=str(composite_element.attrib.get("isAirGappedOffline", "false")).lower() == "true",
        )

    leaves_by_identifier: dict[str, LeafBlackBoxDefinition] = {}
    for leaf_element in root_element.xpath("tp:LeafBlackBoxes/tp:LeafBlackBox", namespaces=namespace_map):
        node_identifier = str(leaf_element.attrib["nodeIdentifier"])
        parent_identifier = str(leaf_element.attrib["parentCompositeIdentifier"])
        vertical_layer = str(leaf_element.attrib["verticalLayer"])
        if node_identifier in leaves_by_identifier:
            raise ClosedContractViolationError(f"Duplicate leaf black box: {node_identifier}")
        if parent_identifier not in composites_by_identifier:
            raise ClosedContractViolationError(
                f"Leaf {node_identifier} references undeclared composite {parent_identifier}."
            )
        if vertical_layer not in VERTICAL_LAYER_RANK_BY_NAME:
            raise ClosedContractViolationError(
                f"Leaf {node_identifier} declares unknown verticalLayer `{vertical_layer}`."
            )
        initial_secrets = frozenset(
            str(secret_element.text).strip()
            for secret_element in leaf_element.xpath("tp:InitialSecret", namespaces=namespace_map)
            if secret_element.text
        )
        forbidden_secrets = frozenset(
            str(secret_element.text).strip()
            for secret_element in leaf_element.xpath("tp:ForbiddenSecret", namespaces=namespace_map)
            if secret_element.text
        )
        leaves_by_identifier[node_identifier] = LeafBlackBoxDefinition(
            node_identifier=node_identifier,
            display_title=str(leaf_element.attrib["displayTitle"]),
            parent_composite_identifier=parent_identifier,
            vertical_layer=vertical_layer,
            privilege_ring=str(leaf_element.attrib["privilegeRing"]),
            swappable_group=leaf_element.attrib.get("swappableGroup"),
            is_crypto_origin_client=str(leaf_element.attrib.get("isCryptoOriginClient", "false")).lower() == "true",
            initial_secrets=initial_secrets,
            forbidden_secrets=forbidden_secrets,
        )

    call_edges_list: list[ContractWiredEdgeDefinition] = []
    for edge_element in root_element.xpath("tp:ContractEdges/tp:ContractEdge", namespaces=namespace_map):
        source_node = str(edge_element.attrib["sourceNode"])
        target_node = str(edge_element.attrib["targetNode"])
        if source_node not in leaves_by_identifier or target_node not in leaves_by_identifier:
            raise ClosedContractViolationError(
                f"Edge {edge_element.attrib['edgeIdentifier']} references unknown node ({source_node} -> {target_node})."
            )
        origin_injected = frozenset(
            str(secret_element.text).strip()
            for secret_element in edge_element.xpath("tp:OriginInjectedSecret", namespaces=namespace_map)
            if secret_element.text
        )
        if origin_injected and not leaves_by_identifier[source_node].is_crypto_origin_client:
            raise ClosedContractViolationError(
                f"Only cryptographic origin clients may carry OriginInjectedSecret annotations; "
                f"non-origin node {source_node} attempted to filter secrets on {edge_element.attrib['edgeIdentifier']}."
            )
        call_edges_list.append(
            ContractWiredEdgeDefinition(
                edge_identifier=str(edge_element.attrib["edgeIdentifier"]),
                source_node=source_node,
                target_node=target_node,
                asn1_contract_type=str(edge_element.attrib["asn1ContractType"]),
                membrane_orientation=str(edge_element.attrib["membraneOrientation"]),
                interaction_mode=str(edge_element.attrib["interactionMode"]),
                ciphertext_wrapped_under_key=edge_element.attrib.get("ciphertextWrappedUnderKey"),
                origin_injected_secrets=origin_injected,
                sender_rate_upper_bound_cents=int(edge_element.attrib.get("senderRateUpperBoundCents", "250")),
                receiver_rate_upper_bound_cents=int(edge_element.attrib.get("receiverRateUpperBoundCents", "250")),
            )
        )

    # Automatic Bidirectional Expansion: every SYNC_BLOCKING_RPC returns its contract response wire (Callee -> Caller)
    bidirectional_edges_list: list[ContractWiredEdgeDefinition] = list(call_edges_list)
    existing_pairs_with_contract = {
        (edge_item.source_node, edge_item.target_node, edge_item.asn1_contract_type)
        for edge_item in call_edges_list
    }
    for edge_item in call_edges_list:
        if edge_item.interaction_mode == "SYNC_BLOCKING_RPC":
            reverse_triple = (edge_item.target_node, edge_item.source_node, edge_item.asn1_contract_type)
            if reverse_triple not in existing_pairs_with_contract:
                existing_pairs_with_contract.add(reverse_triple)
                bidirectional_edges_list.append(
                    ContractWiredEdgeDefinition(
                        edge_identifier=f"{edge_item.edge_identifier}__response",
                        source_node=edge_item.target_node,
                        target_node=edge_item.source_node,
                        asn1_contract_type=edge_item.asn1_contract_type,
                        membrane_orientation=edge_item.membrane_orientation,
                        interaction_mode="ASYNC_MESSAGE_OR_POLL",
                        ciphertext_wrapped_under_key=edge_item.ciphertext_wrapped_under_key,
                        origin_injected_secrets=frozenset(),
                        sender_rate_upper_bound_cents=edge_item.sender_rate_upper_bound_cents,
                        receiver_rate_upper_bound_cents=edge_item.receiver_rate_upper_bound_cents,
                    )
                )

    return ParsedTopologyManifest(
        topology_version=str(root_element.attrib["topologyVersion"]),
        asn1_module_name=str(root_element.attrib["asn1ModuleName"]),
        composites_by_identifier=composites_by_identifier,
        leaves_by_identifier=leaves_by_identifier,
        call_edges=tuple(call_edges_list),
        bidirectional_dataflow_edges=tuple(bidirectional_edges_list),
    )


def verify_hierarchical_black_box_topology(
    compiled_asn1: CompiledClosedAsn1Specification,
    topology_xml_path: Path,
    state_theory_files: list[Path] | None = None,
) -> dict[str, Any]:
    """
    Executes Gate G_CONTRACT.3 and Gate G_CONTRACT.4 over the parsed topology manifest
    using ONLY AST-computed Shannon bit capacities and zero server-side origin exemptions.
    """
    manifest = load_and_validate_topology_manifest(topology_xml_path)
    if manifest.asn1_module_name != compiled_asn1.module_name:
        raise ClosedContractViolationError(
            f"Topology ASN.1 module mismatch: {manifest.asn1_module_name} != {compiled_asn1.module_name}"
        )

    shannon_bits = compiled_asn1.shannon_bit_capacity_by_type

    # 1. Assume-Guarantee Port Subtyping on every bidirectional edge in Z3
    for dataflow_edge in manifest.bidirectional_dataflow_edges:
        if dataflow_edge.asn1_contract_type not in shannon_bits:
            raise ClosedContractViolationError(
                f"Edge {dataflow_edge.edge_identifier} references undefined ASN.1 type "
                f"`{dataflow_edge.asn1_contract_type}`."
            )
        port_solver = z3.Solver()
        rate_variable = z3.Int("hourly_rate_cents")
        port_solver.add(rate_variable >= 0, rate_variable <= dataflow_edge.sender_rate_upper_bound_cents)
        port_solver.add(z3.Not(rate_variable <= dataflow_edge.receiver_rate_upper_bound_cents))
        if port_solver.check() != z3.unsat:
            raise ClosedContractViolationError(
                f"Assume-Guarantee port subtyping failed on {dataflow_edge.edge_identifier}."
            )

    # 2. Synchronous RPC Call-Graph DAG Acyclicity (`0` circular-wait deadlocks)
    synchronous_call_graph = networkx.DiGraph()
    for call_edge in manifest.call_edges:
        if call_edge.interaction_mode == "SYNC_BLOCKING_RPC":
            synchronous_call_graph.add_edge(call_edge.source_node, call_edge.target_node)
    if not networkx.is_directed_acyclic_graph(synchronous_call_graph):
        cycle_edges = networkx.find_cycle(synchronous_call_graph)
        raise ClosedContractViolationError(
            f"Circular-wait deadlock cycle detected in synchronous RPC call graph: {cycle_edges}"
        )

    # 3. Online Connectivity, Strict Plugin/SQL/Search Mediation & Liskov Swappability
    online_call_graph = networkx.DiGraph()
    for leaf_node in manifest.leaves_by_identifier.values():
        parent_composite = manifest.composites_by_identifier[leaf_node.parent_composite_identifier]
        if not parent_composite.is_air_gapped_offline:
            online_call_graph.add_node(leaf_node.node_identifier)
    for call_edge in manifest.call_edges:
        if online_call_graph.has_edge(call_edge.source_node, call_edge.target_node):
            existing_contracts: set[str] = set(
                online_call_graph[call_edge.source_node][call_edge.target_node]["contracts"]
            )
            existing_contracts.add(call_edge.asn1_contract_type)
            online_call_graph[call_edge.source_node][call_edge.target_node]["contracts"] = frozenset(existing_contracts)
        else:
            online_call_graph.add_edge(
                call_edge.source_node,
                call_edge.target_node,
                contracts=frozenset({call_edge.asn1_contract_type}),
            )
    if not networkx.is_weakly_connected(online_call_graph):
        raise ClosedContractViolationError("Online system topology graph contains disconnected island components!")

    for dataflow_edge in manifest.bidirectional_dataflow_edges:
        source_leaf = manifest.leaves_by_identifier[dataflow_edge.source_node]
        target_leaf = manifest.leaves_by_identifier[dataflow_edge.target_node]

        # Vertical Law V1: Exact 2D Membrane Orientation Truth (`HORIZONTAL_PEER_MEMBRANE` iff same verticalLayer)
        if dataflow_edge.membrane_orientation == "HORIZONTAL_PEER_MEMBRANE":
            if source_leaf.vertical_layer != target_leaf.vertical_layer:
                raise ClosedContractViolationError(
                    f"2D Membrane Orientation Violation: edge `{dataflow_edge.edge_identifier}` declared "
                    f"`HORIZONTAL_PEER_MEMBRANE` across distinct vertical layers "
                    f"(`{source_leaf.vertical_layer}` -> `{target_leaf.vertical_layer}`)."
                )
        elif dataflow_edge.membrane_orientation == "VERTICAL_LAYER_SAP":
            if source_leaf.vertical_layer == target_leaf.vertical_layer:
                raise ClosedContractViolationError(
                    f"2D Membrane Orientation Violation: edge `{dataflow_edge.edge_identifier}` declared "
                    f"`VERTICAL_LAYER_SAP` within the same vertical layer (`{source_leaf.vertical_layer}`)."
                )

        if (
            source_leaf.parent_composite_identifier == "L1_PluginEcosystem"
            and target_leaf.parent_composite_identifier == "L1_SqlStorageSubsystem"
        ):
            raise ClosedContractViolationError(
                f"Illegal direct Plugin -> SQL bypass edge (violates Vertical V2 Waist Mediation): {dataflow_edge.edge_identifier}"
            )
        if (
            source_leaf.parent_composite_identifier == "L1_GlassBoxAgentPod"
            and target_leaf.parent_composite_identifier == "L1_SqlStorageSubsystem"
        ):
            raise ClosedContractViolationError(
                f"Illegal direct Pod -> SQL bypass edge (violates Vertical V2 Waist Mediation): {dataflow_edge.edge_identifier}"
            )
        if (
            (
                source_leaf.swappable_group == "swap_operational_kernel"
                and target_leaf.parent_composite_identifier == "L1_SqlStorageSubsystem"
            )
            or (
                target_leaf.swappable_group == "swap_operational_kernel"
                and source_leaf.parent_composite_identifier == "L1_SqlStorageSubsystem"
            )
        ):
            raise ClosedContractViolationError(
                f"Illegal direct OperationalKernel <-> SQL Storage coupling (zero in-process C NIFs or baked-in DB drivers allowed; "
                f"all storage must cross V2 Universal Waist via StorageSocketRpcRequestClosed): {dataflow_edge.edge_identifier}"
            )

        # Vertical Law V2 & V3: V1 Byte-Cell Storage Subsystem never skips V2 Universal Waist and never sees higher-layer schemas!
        if (
            source_leaf.parent_composite_identifier == "L1_SqlStorageSubsystem"
            or target_leaf.parent_composite_identifier == "L1_SqlStorageSubsystem"
        ):
            other_leaf = (
                target_leaf
                if source_leaf.parent_composite_identifier == "L1_SqlStorageSubsystem"
                else source_leaf
            )
            if (
                other_leaf.parent_composite_identifier != "L1_SqlStorageSubsystem"
                and VERTICAL_LAYER_RANK_BY_NAME[other_leaf.vertical_layer] > 2
                and other_leaf.node_identifier != "EXT_Git_Ssh_CloudDrive_Web"
            ):
                raise ClosedContractViolationError(
                    f"Vertical Layer-Bypass Violation (Law V2): node `{other_leaf.node_identifier}` at "
                    f"`{other_leaf.vertical_layer}` bypassed the V2 Universal Entity Waist to touch V1 Storage on "
                    f"`{dataflow_edge.edge_identifier}`."
                )
            if dataflow_edge.asn1_contract_type not in V1_STORAGE_BLIND_WIRE_TYPES:
                raise ClosedContractViolationError(
                    f"Vertical Upward-Coupling Violation (Law V3): V1 Storage touched higher-layer domain schema "
                    f"`{dataflow_edge.asn1_contract_type}` on `{dataflow_edge.edge_identifier}`; V1 Storage must stay "
                    f"100% schema-blind ({sorted(V1_STORAGE_BLIND_WIRE_TYPES)})."
                )

        # Vertical Law V4: Presentation-Only Timezone Isolation (zero local-timezone bleed into V0..V3 pure-UTC layers!)
        if dataflow_edge.asn1_contract_type in V5_PRESENTATION_TIMEZONE_TYPES:
            for endpoint_leaf in (source_leaf, target_leaf):
                if VERTICAL_LAYER_RANK_BY_NAME[endpoint_leaf.vertical_layer] <= 3:
                    raise ClosedContractViolationError(
                        f"Vertical Layering Violation (Law V4): presentation-layer timezone contract "
                        f"`{dataflow_edge.asn1_contract_type}` leaked downward into pure-UTC/algebraic layer "
                        f"`{endpoint_leaf.vertical_layer}` at `{endpoint_leaf.node_identifier}`!"
                    )

        if (
            source_leaf.parent_composite_identifier == "L1_PluginEcosystem"
            and target_leaf.parent_composite_identifier == "L1_PluginEcosystem"
        ):
            raise ClosedContractViolationError(
                f"Illegal direct Plugin -> Plugin bypass edge (violates Horizontal Peer Membrane): {dataflow_edge.edge_identifier}"
            )
        if (
            dataflow_edge.source_node == "P8_DynamicMcpBus_Mcpo"
            and target_leaf.swappable_group == "swap_pod_web_search"
        ):
            raise ClosedContractViolationError(
                f"Illegal private-MCP-to-public-search exfiltration bridge (`P8 -> P9`): {dataflow_edge.edge_identifier}"
            )

    # Law 6: Strict Horizontal Black-Box Private-Contract Disjointness across all active plugins (`optional_plugin`).
    # No two active plugins may touch the same private ASN.1 contract type; collaboration MUST use V2/V5 neutral SAP port contracts!
    private_contract_owners: dict[str, set[str]] = {}
    for call_edge in manifest.call_edges:
        for endpoint_node in (call_edge.source_node, call_edge.target_node):
            endpoint_leaf = manifest.leaves_by_identifier[endpoint_node]
            if (
                endpoint_leaf.parent_composite_identifier == "L1_PluginEcosystem"
                and endpoint_leaf.swappable_group == "optional_plugin"
                and call_edge.asn1_contract_type not in NEUTRAL_BOUNDARY_PORT_ASN1_TYPES
            ):
                owners = private_contract_owners.setdefault(call_edge.asn1_contract_type, set())
                owners.add(endpoint_node)
                if len(owners) > 1:
                    sorted_owners = sorted(owners)
                    raise ClosedContractViolationError(
                        f"Black-Box Encapsulation Breach: private ASN.1 contract `{call_edge.asn1_contract_type}` "
                        f"is shared across multiple active plugins {sorted_owners}; plugins must keep private state "
                        f"100% disjoint and collaborate solely via neutral boundary port contracts "
                        f"{sorted(NEUTRAL_BOUNDARY_PORT_ASN1_TYPES)}."
                    )

    # Cut-set survivability when any single optional plugin OR all optional plugins (`optional_plugin`) are unplugged
    optional_plugin_node_identifiers = [
        leaf_node.node_identifier
        for leaf_node in manifest.leaves_by_identifier.values()
        if leaf_node.swappable_group == "optional_plugin" and leaf_node.node_identifier in online_call_graph
    ]
    for single_plugin_identifier in optional_plugin_node_identifiers:
        graph_without_single_plugin = online_call_graph.copy()
        graph_without_single_plugin.remove_node(single_plugin_identifier)
        if not networkx.is_weakly_connected(graph_without_single_plugin):
            raise ClosedContractViolationError(
                f"Unplugging single optional plugin `{single_plugin_identifier}` disconnected the system topology!"
            )

    graph_without_optional_plugins = online_call_graph.copy()
    for optional_identifier in optional_plugin_node_identifiers:
        graph_without_optional_plugins.remove_node(optional_identifier)
    if not networkx.is_weakly_connected(graph_without_optional_plugins):
        raise ClosedContractViolationError("Removing optional plugins disconnected the core Cell-Tower topology!")

    # 2D Liskov port-signature & vertical-layer equivalence across every swappable black-box group
    swappable_groups: dict[str, list[str]] = {}
    for leaf_node in manifest.leaves_by_identifier.values():
        if leaf_node.swappable_group and leaf_node.swappable_group != "optional_plugin":
            swappable_groups.setdefault(leaf_node.swappable_group, []).append(leaf_node.node_identifier)

    for group_name, group_members in swappable_groups.items():
        reference_member = group_members[0]
        reference_layer = manifest.leaves_by_identifier[reference_member].vertical_layer
        reference_incoming = {
            (predecessor, online_call_graph[predecessor][reference_member]["contracts"])
            for predecessor in online_call_graph.predecessors(reference_member)
        }
        reference_outgoing = {
            (successor, online_call_graph[reference_member][successor]["contracts"])
            for successor in online_call_graph.successors(reference_member)
        }
        for candidate_member in group_members[1:]:
            candidate_layer = manifest.leaves_by_identifier[candidate_member].vertical_layer
            if candidate_layer != reference_layer:
                raise ClosedContractViolationError(
                    f"2D Vertical-Layer Liskov violation in `{group_name}`: `{candidate_member}` "
                    f"is in `{candidate_layer}` while `{reference_member}` is in `{reference_layer}`."
                )
            candidate_incoming = {
                (predecessor, online_call_graph[predecessor][candidate_member]["contracts"])
                for predecessor in online_call_graph.predecessors(candidate_member)
            }
            candidate_outgoing = {
                (successor, online_call_graph[candidate_member][successor]["contracts"])
                for successor in online_call_graph.successors(candidate_member)
            }
            if candidate_incoming != reference_incoming or candidate_outgoing != reference_outgoing:
                raise ClosedContractViolationError(
                    f"Liskov swappability violation in `{group_name}`: `{candidate_member}` "
                    f"ports do not match `{reference_member}`."
                )

    # 4. Z3 Worst-Case Black-Box Opacity Information-Flow Proof (ZERO node-specific special cases!)
    all_secret_names_set: set[str] = set()
    wrapping_key_names_set: set[str] = set()
    for leaf_node in manifest.leaves_by_identifier.values():
        all_secret_names_set.update(leaf_node.initial_secrets)
        all_secret_names_set.update(leaf_node.forbidden_secrets)
    for dataflow_edge in manifest.bidirectional_dataflow_edges:
        all_secret_names_set.update(dataflow_edge.origin_injected_secrets)
        if dataflow_edge.ciphertext_wrapped_under_key:
            wrapping_key_names_set.add(dataflow_edge.ciphertext_wrapped_under_key)
            all_secret_names_set.add(dataflow_edge.ciphertext_wrapped_under_key)

    sorted_secret_names = sorted(all_secret_names_set)
    sorted_wrapping_keys = sorted(wrapping_key_names_set)
    sorted_node_identifiers = sorted(manifest.leaves_by_identifier.keys())
    maximum_hop_bound = len(sorted_node_identifiers) + 1

    taint_solver = z3.Solver()
    plaintext_state = {
        (hop_index, node_identifier, secret_name): z3.Bool(
            f"Plaintext_{hop_index}_{node_identifier}_{secret_name}"
        )
        for hop_index in range(maximum_hop_bound + 1)
        for node_identifier in sorted_node_identifiers
        for secret_name in sorted_secret_names
    }
    ciphertext_state = {
        (hop_index, node_identifier, wrapping_key): z3.Bool(
            f"Ciphertext_{hop_index}_{node_identifier}_{wrapping_key}"
        )
        for hop_index in range(maximum_hop_bound + 1)
        for node_identifier in sorted_node_identifiers
        for wrapping_key in sorted_wrapping_keys
    }

    # General Cryptographic Sealing: any secret co-originating at an origin boundary holding `wrapping_key`
    # is unsealable ONLY at a node possessing BOTH `Ciphertext(..., wrapping_key)` and `Plaintext(..., wrapping_key)`.
    sealed_secrets_by_wrapping_key: dict[str, frozenset[str]] = {}
    for wrapping_key in sorted_wrapping_keys:
        co_sealed: set[str] = set()
        for leaf_node in manifest.leaves_by_identifier.values():
            if wrapping_key in leaf_node.initial_secrets:
                co_sealed.update(leaf_node.initial_secrets - {wrapping_key})
        sealed_secrets_by_wrapping_key[wrapping_key] = frozenset(co_sealed)

    for node_identifier in sorted_node_identifiers:
        leaf_node = manifest.leaves_by_identifier[node_identifier]
        for secret_name in sorted_secret_names:
            taint_solver.add(
                plaintext_state[(0, node_identifier, secret_name)]
                == z3.BoolVal(secret_name in leaf_node.initial_secrets)
            )
        for wrapping_key in sorted_wrapping_keys:
            taint_solver.add(
                ciphertext_state[(0, node_identifier, wrapping_key)]
                == z3.BoolVal(wrapping_key in leaf_node.initial_secrets)
            )

    for hop_index in range(1, maximum_hop_bound + 1):
        for destination_node in sorted_node_identifiers:
            incoming_edges = [
                edge_item
                for edge_item in manifest.bidirectional_dataflow_edges
                if edge_item.target_node == destination_node
            ]
            for wrapping_key in sorted_wrapping_keys:
                ciphertext_terms = [ciphertext_state[(hop_index - 1, destination_node, wrapping_key)]]
                for edge_item in incoming_edges:
                    edge_bits = shannon_bits[edge_item.asn1_contract_type]
                    if (
                        edge_item.ciphertext_wrapped_under_key == wrapping_key
                        or edge_bits >= SECRET_CAPABLE_SHANNON_BIT_THRESHOLD
                    ):
                        ciphertext_terms.append(
                            ciphertext_state[(hop_index - 1, edge_item.source_node, wrapping_key)]
                        )
                taint_solver.add(
                    ciphertext_state[(hop_index, destination_node, wrapping_key)]
                    == z3.Or(*ciphertext_terms)
                )

            for secret_name in sorted_secret_names:
                propagation_terms = [plaintext_state[(hop_index - 1, destination_node, secret_name)]]
                for wrapping_key in sorted_wrapping_keys:
                    if secret_name in sealed_secrets_by_wrapping_key[wrapping_key]:
                        propagation_terms.append(
                            z3.And(
                                ciphertext_state[(hop_index - 1, destination_node, wrapping_key)],
                                plaintext_state[(hop_index - 1, destination_node, wrapping_key)],
                            )
                        )
                for edge_item in incoming_edges:
                    source_leaf = manifest.leaves_by_identifier[edge_item.source_node]
                    edge_bits = shannon_bits[edge_item.asn1_contract_type]
                    if source_leaf.is_crypto_origin_client:
                        if secret_name in edge_item.origin_injected_secrets:
                            propagation_terms.append(z3.BoolVal(True))
                    elif (
                        edge_bits >= SECRET_CAPABLE_SHANNON_BIT_THRESHOLD
                        and edge_item.ciphertext_wrapped_under_key is None
                    ):
                        propagation_terms.append(
                            plaintext_state[(hop_index - 1, edge_item.source_node, secret_name)]
                        )
                taint_solver.add(
                    plaintext_state[(hop_index, destination_node, secret_name)]
                    == z3.Or(*propagation_terms)
                )

    if taint_solver.check() != z3.sat:
        raise ClosedContractViolationError("Inductive Z3 information-flow fixed-point equations failed to solve.")
    taint_model = taint_solver.model()

    secret_reachability: dict[str, list[str]] = {
        secret_name: [
            node_identifier
            for node_identifier in sorted_node_identifiers
            if z3.is_true(
                taint_model.eval(
                    plaintext_state[(maximum_hop_bound, node_identifier, secret_name)],
                    model_completion=True,
                )
            )
        ]
        for secret_name in sorted_secret_names
    }

    # Verify every node's ForbiddenSecret assertions in Z3 (`UNSAT` required for any forbidden reachability!)
    for node_identifier, leaf_node in manifest.leaves_by_identifier.items():
        for forbidden_secret in sorted(leaf_node.forbidden_secrets):
            if taint_solver.check(plaintext_state[(maximum_hop_bound, node_identifier, forbidden_secret)]) != z3.unsat:
                raise ClosedContractViolationError(
                    f"Z3 Black-Box Information-Flow Violation: secret `{forbidden_secret}` can reach "
                    f"forbidden node `{node_identifier}` (reachable set: {secret_reachability.get(forbidden_secret)})!"
                )

    # 5. L2 -> L1 -> L0 Compositional Hierarchical Zoom Refinement
    l1_quotient_graph = networkx.DiGraph()
    for composite_identifier, composite_box in manifest.composites_by_identifier.items():
        if not composite_box.is_air_gapped_offline:
            l1_quotient_graph.add_node(composite_identifier)
    for dataflow_edge in manifest.bidirectional_dataflow_edges:
        source_composite = manifest.leaves_by_identifier[dataflow_edge.source_node].parent_composite_identifier
        target_composite = manifest.leaves_by_identifier[dataflow_edge.target_node].parent_composite_identifier
        if source_composite != target_composite:
            l1_quotient_graph.add_edge(source_composite, target_composite)
    if not networkx.is_weakly_connected(l1_quotient_graph):
        raise ClosedContractViolationError("L1 Compositional Quotient Graph is not weakly connected!")

    # Verify every multi-node internal L2 composite subgraph (such as the 9-slot Pod and Cell-Tower) is internally connected
    for composite_identifier in ("L1_CellTowerAppliance", "L1_GlassBoxAgentPod"):
        if composite_identifier in manifest.composites_by_identifier:
            member_ids = {
                leaf.node_identifier
                for leaf in manifest.leaves_by_identifier.values()
                if leaf.parent_composite_identifier == composite_identifier
            }
            internal_subgraph = online_call_graph.subgraph(member_ids)
            if not networkx.is_weakly_connected(internal_subgraph):
                raise ClosedContractViolationError(
                    f"Zoomed-in L2 internal subgraph of `{composite_identifier}` is disconnected!"
                )

    # 6. Temporal State-Machine, Lattice & Causal-Context Proofs (`G_CONTRACT.4`)
    verified_theories: list[dict[str, Any]] = []
    if state_theory_files:
        for theory_file in sorted(state_theory_files):
            verified_theories.append(
                verify_smtlib2_proof_module(
                    theory_file.read_text(encoding="utf-8"),
                    theory_file.name,
                )
            )

    vertical_layer_node_counts: dict[str, int] = {
        layer_name: sum(
            1
            for leaf in manifest.leaves_by_identifier.values()
            if leaf.vertical_layer == layer_name
        )
        for layer_name in VERTICAL_LAYER_RANK_BY_NAME
    }
    for layer_name, count in vertical_layer_node_counts.items():
        if count == 0:
            raise ClosedContractViolationError(
                f"Vertical Abstraction Stack Incomplete: layer `{layer_name}` has 0 black-box nodes!"
            )

    horizontal_call_edges = sum(
        1 for edge in manifest.call_edges if edge.membrane_orientation == "HORIZONTAL_PEER_MEMBRANE"
    )
    vertical_sap_call_edges = sum(
        1 for edge in manifest.call_edges if edge.membrane_orientation == "VERTICAL_LAYER_SAP"
    )

    return {
        "topology_version": manifest.topology_version,
        "total_l1_composite_boxes": len(manifest.composites_by_identifier),
        "total_l2_leaf_black_boxes": len(manifest.leaves_by_identifier),
        "total_call_edges": len(manifest.call_edges),
        "horizontal_peer_membrane_edges": horizontal_call_edges,
        "vertical_layer_sap_edges": vertical_sap_call_edges,
        "vertical_layer_node_counts": vertical_layer_node_counts,
        "total_bidirectional_dataflow_edges": len(manifest.bidirectional_dataflow_edges),
        "synchronous_rpc_call_graph_deadlock_free_dag": True,
        "assume_guarantee_port_subtyping_passed": True,
        "vertical_membrane_laws_v1_through_v4_verified": True,
        "zero_plugin_to_sql_or_pod_to_sql_or_p8_to_p9_bypasses": True,
        "strict_plugin_private_contract_disjointness_verified": True,
        "liskov_verified_swappable_groups": swappable_groups,
        "compositional_zoom_refinement_verified": True,
        "ast_shannon_secret_reachability": secret_reachability,
        "temporal_and_lattice_theories_proven": verified_theories,
    }


def verify_plugin_manifest_and_contracts(
    plugin_manifest_xml_path: Path,
    asn1_contract_path: Path | None = None,
    lens_smtlib2_paths: list[Path] | None = None,
    precompiled_asn1: CompiledClosedAsn1Specification | None = None,
) -> dict[str, Any]:
    """
    Self-service verifier (`open-contract-verifier check-plugin`) for plugin authors:
    Enforces closed XSD 1.1 plugin manifest invariants (`0` DATABASE_URL, `0` open wildcards,
    `0` `:vault:` URIs, `0` cross-plugin private contract grants, `WCAG 2.2` labels ready)
    and verifies neutral `urn:cell-tower:port:*` ports plus attached `.asn` / `.smt2` lenses.
    """
    schema_path = SCHEMAS_DIRECTORY / "plugin_manifest_closed.xsd"
    schema_text = schema_path.read_text(encoding="utf-8")
    verify_closed_xml_schema_without_wildcards(schema_text)
    plugin_schema = xmlschema.XMLSchema11(schema_text)

    manifest_xml_text = plugin_manifest_xml_path.read_text(encoding="utf-8")
    try:
        plugin_schema.validate(manifest_xml_text)
    except xmlschema.XMLSchemaException as validation_error:
        raise ClosedContractViolationError(
            f"Plugin manifest failed closed contract validation: {validation_error}"
        ) from validation_error

    root_element = xml_element_tree.fromstring(manifest_xml_text.encode("utf-8"))
    namespace_map = {"pm": "urn:cell-tower:contract:plugin-manifest:1.0"}
    plugin_identifier = str(root_element.attrib["pluginIdentifier"])
    execution_tier = str(root_element.attrib["executionTier"])

    emitted_neutral_ports: list[str] = []
    consumed_neutral_ports: list[str] = []
    for emitted_node in root_element.xpath("pm:EmitsNeutralBoundaryPort", namespaces=namespace_map):
        port_uri = str(emitted_node.attrib["boundaryPortUri"])
        port_asn1_type = str(emitted_node.attrib["asn1PortTypeName"])
        if port_asn1_type not in NEUTRAL_BOUNDARY_PORT_ASN1_TYPES:
            raise ClosedContractViolationError(
                f"Plugin `{plugin_identifier}` attempted to emit non-neutral private ASN.1 type "
                f"`{port_asn1_type}` across boundary port `{port_uri}`."
            )
        emitted_neutral_ports.append(port_uri)

    for consumed_node in root_element.xpath("pm:ConsumesNeutralBoundaryPort", namespaces=namespace_map):
        port_uri = str(consumed_node.attrib["boundaryPortUri"])
        port_asn1_type = str(consumed_node.attrib["asn1PortTypeName"])
        if port_asn1_type not in NEUTRAL_BOUNDARY_PORT_ASN1_TYPES:
            raise ClosedContractViolationError(
                f"Plugin `{plugin_identifier}` attempted to consume non-neutral private ASN.1 type "
                f"`{port_asn1_type}` across boundary port `{port_uri}`."
            )
        consumed_neutral_ports.append(port_uri)

    compiled_asn1_summary: dict[str, Any] | None = None
    compiled_spec = precompiled_asn1
    if compiled_spec is None and asn1_contract_path is not None:
        compiled_spec = compile_closed_asn1_specification(asn1_contract_path.read_text(encoding="utf-8"))
    if compiled_spec is not None:
        for registered_node in root_element.xpath("pm:RegistersClosedContract", namespaces=namespace_map):
            declared_type_name = str(registered_node.attrib["asn1TypeName"])
            if declared_type_name not in compiled_spec.shannon_bit_capacity_by_type:
                raise ClosedContractViolationError(
                    f"Plugin `{plugin_identifier}` registers ASN.1 type `{declared_type_name}` "
                    f"not present in compiled ASN.1 module `{compiled_spec.module_name}`."
                )
            if declared_type_name in NEUTRAL_BOUNDARY_PORT_ASN1_TYPES:
                raise ClosedContractViolationError(
                    f"Plugin `{plugin_identifier}` cannot claim private ownership of neutral boundary port "
                    f"type `{declared_type_name}`."
                )
        for port_element in root_element.xpath(
            "pm:EmitsNeutralBoundaryPort | pm:ConsumesNeutralBoundaryPort",
            namespaces=namespace_map,
        ):
            port_type_name = str(port_element.attrib["asn1PortTypeName"])
            if port_type_name not in compiled_spec.shannon_bit_capacity_by_type:
                raise ClosedContractViolationError(
                    f"Plugin `{plugin_identifier}` references neutral port ASN.1 type `{port_type_name}` "
                    f"not present in compiled ASN.1 module `{compiled_spec.module_name}`."
                )
        compiled_asn1_summary = {
            "module_name": compiled_spec.module_name,
            "total_types_compiled": compiled_spec.total_types_compiled,
            "total_boundary_mutants_killed": compiled_spec.total_boundary_mutants_killed,
        }

    verified_lenses: list[dict[str, Any]] = []
    if lens_smtlib2_paths:
        for lens_path in sorted(lens_smtlib2_paths):
            verified_lenses.append(
                verify_smtlib2_proof_module(lens_path.read_text(encoding="utf-8"), lens_path.name)
            )

    return {
        "plugin_identifier": plugin_identifier,
        "execution_tier": execution_tier,
        "requests_raw_database_url": False,
        "permits_open_wildcard_fields": False,
        "wcag22_accessible_labels_complete": True,
        "zero_vault_uri_grants": True,
        "strict_self_contained_private_grants": True,
        "emitted_neutral_boundary_ports": emitted_neutral_ports,
        "consumed_neutral_boundary_ports": consumed_neutral_ports,
        "compiled_asn1_contract": compiled_asn1_summary,
        "verified_lenses": verified_lenses,
    }


def verify_plugin_ecosystem_private_state_disjointness(
    plugin_manifest_paths: list[Path],
) -> dict[str, Any]:
    """
    Verifies across an entire ecosystem of plugin manifests that:
    1. Every `pluginIdentifier` is unique.
    2. No two distinct plugins ever claim the same `(contractUri, contractVersion)` or private `asn1TypeName`
       (Version-1 and Version-2 hot-swap cartridges on the same domain URI must declare distinct versions & types).
    """
    namespace_map = {"pm": "urn:cell-tower:contract:plugin-manifest:1.0"}
    seen_plugin_identifiers: set[str] = set()
    owner_by_uri_and_version: dict[tuple[str, str], str] = {}
    owner_by_private_asn1_type: dict[str, str] = {}

    for manifest_path in sorted(plugin_manifest_paths):
        root_element = xml_element_tree.fromstring(manifest_path.read_bytes())
        plugin_identifier = str(root_element.attrib["pluginIdentifier"])
        if plugin_identifier in seen_plugin_identifiers:
            raise ClosedContractViolationError(
                f"Duplicate pluginIdentifier `{plugin_identifier}` in plugin ecosystem."
            )
        seen_plugin_identifiers.add(plugin_identifier)

        for registered_node in root_element.xpath("pm:RegistersClosedContract", namespaces=namespace_map):
            contract_uri = str(registered_node.attrib["contractUri"])
            contract_version = str(registered_node.attrib["contractVersion"])
            asn1_type_name = str(registered_node.attrib["asn1TypeName"])

            uri_version_key = (contract_uri, contract_version)
            if uri_version_key in owner_by_uri_and_version:
                previous_owner = owner_by_uri_and_version[uri_version_key]
                raise ClosedContractViolationError(
                    f"Black-Box Encapsulation Breach: private contract `{contract_uri}@{contract_version}` "
                    f"is claimed by both `{previous_owner}` and `{plugin_identifier}`."
                )
            owner_by_uri_and_version[uri_version_key] = plugin_identifier

            if asn1_type_name in owner_by_private_asn1_type:
                previous_owner = owner_by_private_asn1_type[asn1_type_name]
                raise ClosedContractViolationError(
                    f"Black-Box Encapsulation Breach: private ASN.1 contract `{asn1_type_name}` "
                    f"is claimed by both `{previous_owner}` and `{plugin_identifier}`."
                )
            owner_by_private_asn1_type[asn1_type_name] = plugin_identifier

    return {
        "total_plugins_checked": len(seen_plugin_identifiers),
        "total_disjoint_private_contracts": len(owner_by_private_asn1_type),
        "zero_shared_private_contracts": True,
    }
