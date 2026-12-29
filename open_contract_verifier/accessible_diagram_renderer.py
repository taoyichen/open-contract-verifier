"""Deterministic L0/L1/L2 Mermaid, WCAG 2.2 AA/AAA accessible SVG, and screen-reader HTML adjacency table renderer."""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any

from open_contract_verifier.closed_contract_compiler import (
    ClosedContractViolationError,
    CompiledClosedAsn1Specification,
)
from open_contract_verifier.hierarchical_topology_prover import (
    ContractWiredEdgeDefinition,
    LeafBlackBoxDefinition,
    ParsedTopologyManifest,
    load_and_validate_topology_manifest,
)


def _sanitize_mermaid_label(raw_text: str) -> str:
    return raw_text.replace('"', "'").replace("<", "(").replace(">", ")")


def _render_accessible_box_list_svg(
    diagram_identifier: str,
    diagram_title: str,
    diagram_description: str,
    boxes: list[tuple[str, str, str]],
    edge_summaries: list[str],
) -> str:
    """
    Renders a deterministic, high-contrast WCAG 2.2 AAA (`>= 12:1` contrast) vector SVG
    with `role="img"`, `aria-labelledby`, `aria-describedby`, `<title>`, and `<desc>`.
    """
    box_height = 68
    box_gap = 16
    header_height = 92
    edge_section_height = max(80, 32 + 24 * len(edge_summaries))
    total_height = header_height + len(boxes) * (box_height + box_gap) + edge_section_height + 32
    svg_width = 980

    title_id = f"svg-title-{diagram_identifier}"
    description_id = f"svg-description-{diagram_identifier}"

    svg_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_width} {total_height}" '
            f'width="{svg_width}" height="{total_height}" role="img" '
            f'aria-labelledby="{title_id}" aria-describedby="{description_id}">'
        ),
        f'  <title id="{title_id}">{html.escape(diagram_title)}</title>',
        f'  <desc id="{description_id}">{html.escape(diagram_description)}</desc>',
        f'  <rect x="0" y="0" width="{svg_width}" height="{total_height}" fill="#0B132B"/>',
        (
            f'  <text x="28" y="42" fill="#FFFFFF" font-family="system-ui, -apple-system, sans-serif" '
            f'font-size="22" font-weight="700">{html.escape(diagram_title)}</text>'
        ),
        (
            f'  <text x="28" y="70" fill="#E0FBFC" font-family="system-ui, -apple-system, sans-serif" '
            f'font-size="14">{html.escape(diagram_description)}</text>'
        ),
    ]

    current_y = header_height
    for box_identifier, primary_label, secondary_label in boxes:
        svg_lines.extend(
            [
                (
                    f'  <rect x="28" y="{current_y}" width="{svg_width - 56}" height="{box_height}" '
                    f'rx="8" ry="8" fill="#1C2541" stroke="#6FFFE9" stroke-width="2"/>'
                ),
                (
                    f'  <text x="46" y="{current_y + 28}" fill="#FFFFFF" '
                    f'font-family="monospace" font-size="15" font-weight="700">'
                    f'{html.escape(box_identifier)} — {html.escape(primary_label)}</text>'
                ),
                (
                    f'  <text x="46" y="{current_y + 52}" fill="#E0FBFC" '
                    f'font-family="system-ui, -apple-system, sans-serif" font-size="13">'
                    f'{html.escape(secondary_label)}</text>'
                ),
            ]
        )
        current_y += box_height + box_gap

    current_y += 12
    svg_lines.append(
        f'  <text x="28" y="{current_y}" fill="#6FFFE9" font-family="system-ui, -apple-system, sans-serif" '
        f'font-size="16" font-weight="700">Verified Closed-Contract Wires (AST Shannon Bit Capacities)</text>'
    )
    current_y += 26
    for edge_summary in edge_summaries:
        svg_lines.append(
            f'  <text x="36" y="{current_y}" fill="#FFFFFF" font-family="monospace" font-size="13">'
            f'{html.escape(edge_summary)}</text>'
        )
        current_y += 24

    svg_lines.append("</svg>\n")
    return "\n".join(svg_lines)


def _build_level1_quotient_mermaid(
    manifest: ParsedTopologyManifest,
    shannon_bits: dict[str, float],
) -> tuple[str, list[tuple[str, str, str]], list[str]]:
    lines = ["flowchart TB"]
    svg_boxes: list[tuple[str, str, str]] = []
    for composite_id, composite_box in manifest.composites_by_identifier.items():
        member_count = sum(
            1
            for leaf in manifest.leaves_by_identifier.values()
            if leaf.parent_composite_identifier == composite_id
        )
        clean_title = _sanitize_mermaid_label(composite_box.display_title)
        lines.append(f'  {composite_id}["{clean_title} ({member_count} L2 Black Boxes)"]')
        svg_boxes.append(
            (
                composite_id,
                composite_box.display_title,
                f"Repository: {composite_box.repository_name} · Internal L2 Black Boxes: {member_count}",
            )
        )

    grouped_cross_edges: dict[tuple[str, str], list[str]] = {}
    for call_edge in manifest.call_edges:
        source_comp = manifest.leaves_by_identifier[call_edge.source_node].parent_composite_identifier
        target_comp = manifest.leaves_by_identifier[call_edge.target_node].parent_composite_identifier
        if source_comp != target_comp:
            bits = shannon_bits[call_edge.asn1_contract_type]
            label = f"{call_edge.asn1_contract_type} ({bits:.1f}b)"
            bucket = grouped_cross_edges.setdefault((source_comp, target_comp), [])
            if label not in bucket:
                bucket.append(label)

    edge_summaries: list[str] = []
    for (source_comp, target_comp), contract_labels in sorted(grouped_cross_edges.items()):
        joined_labels = " / ".join(contract_labels)
        lines.append(f'  {source_comp} -->|"{joined_labels}"| {target_comp}')
        edge_summaries.append(f"{source_comp} -> {target_comp} : {joined_labels}")

    return "\n".join(lines) + "\n", svg_boxes, edge_summaries


def _build_subgraph_zoom_mermaid(
    manifest: ParsedTopologyManifest,
    shannon_bits: dict[str, float],
    target_composites: set[str],
    subgraph_heading: str,
) -> tuple[str, list[tuple[str, str, str]], list[str]]:
    selected_nodes = {
        node_id
        for node_id, leaf in manifest.leaves_by_identifier.items()
        if leaf.parent_composite_identifier in target_composites
    }
    relevant_edges: list[ContractWiredEdgeDefinition] = [
        edge_item
        for edge_item in manifest.call_edges
        if edge_item.source_node in selected_nodes or edge_item.target_node in selected_nodes
    ]
    touched_nodes = set(selected_nodes)
    for edge_item in relevant_edges:
        touched_nodes.add(edge_item.source_node)
        touched_nodes.add(edge_item.target_node)

    lines = ["flowchart TB", f'  subgraph ZoomedView["{_sanitize_mermaid_label(subgraph_heading)}"]']
    svg_boxes: list[tuple[str, str, str]] = []
    for node_id in sorted(selected_nodes):
        leaf: LeafBlackBoxDefinition = manifest.leaves_by_identifier[node_id]
        lines.append(f'    {node_id}["{_sanitize_mermaid_label(leaf.display_title)}"]')
        svg_boxes.append(
            (
                node_id,
                leaf.display_title,
                f"Privilege Ring: {leaf.privilege_ring} · Swappable Group: {leaf.swappable_group or 'fixed'}",
            )
        )
    lines.append("  end")

    for external_id in sorted(touched_nodes - selected_nodes):
        ext_leaf = manifest.leaves_by_identifier[external_id]
        lines.append(f'  {external_id}["External Boundary: {_sanitize_mermaid_label(ext_leaf.display_title)}"]')

    edge_summaries: list[str] = []
    for edge_item in relevant_edges:
        bits = shannon_bits[edge_item.asn1_contract_type]
        arrow = "<-->" if edge_item.interaction_mode == "SYNC_BLOCKING_RPC" else "-->"
        cipher_note = f" [Sealed:{edge_item.ciphertext_wrapped_under_key}]" if edge_item.ciphertext_wrapped_under_key else ""
        label = f"{edge_item.asn1_contract_type} ({bits:.1f} bits){cipher_note}"
        lines.append(f'  {edge_item.source_node} {arrow}|"{label}"| {edge_item.target_node}')
        edge_summaries.append(f"{edge_item.source_node} {arrow} {edge_item.target_node} : {label}")

    return "\n".join(lines) + "\n", svg_boxes, edge_summaries


def _build_accessible_html_and_markdown_tables(
    manifest: ParsedTopologyManifest,
    shannon_bits: dict[str, float],
) -> tuple[str, list[str]]:
    incoming_by_node: dict[str, list[str]] = {node_id: [] for node_id in manifest.leaves_by_identifier}
    outgoing_by_node: dict[str, list[str]] = {node_id: [] for node_id in manifest.leaves_by_identifier}
    for edge_item in manifest.call_edges:
        bits = shannon_bits[edge_item.asn1_contract_type]
        tag = f"{edge_item.asn1_contract_type} ({bits:.1f}b)"
        if tag not in outgoing_by_node[edge_item.source_node]:
            outgoing_by_node[edge_item.source_node].append(tag)
        if tag not in incoming_by_node[edge_item.target_node]:
            incoming_by_node[edge_item.target_node].append(tag)

    markdown_table_lines = [
        "| Black-Box Node Identifier | Vertical Layer (`V0`..`V5`) | Parent `L1` Composite | Swappable Group | Privilege Ring | Accepted Closed Input Contracts | Emitted Closed Output Contracts | Forbidden Secrets (`Z3` Proven `UNSAT`) |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    html_rows: list[str] = []

    for node_id in sorted(manifest.leaves_by_identifier.keys()):
        leaf = manifest.leaves_by_identifier[node_id]
        accepted_text = ", ".join(incoming_by_node[node_id]) or "—"
        emitted_text = ", ".join(outgoing_by_node[node_id]) or "—"
        forbidden_text = ", ".join(sorted(leaf.forbidden_secrets)) or "—"
        swap_text = leaf.swappable_group or "—"

        markdown_table_lines.append(
            f"| `{node_id}` | `{leaf.vertical_layer}` | `{leaf.parent_composite_identifier}` | `{swap_text}` | "
            f"{leaf.privilege_ring} | `{accepted_text}` | `{emitted_text}` | `{forbidden_text}` |"
        )
        html_rows.append(
            "        <tr>"
            f'<th scope="row"><code>{html.escape(node_id)}</code></th>'
            f"<td><code>{html.escape(leaf.vertical_layer)}</code></td>"
            f"<td><code>{html.escape(leaf.parent_composite_identifier)}</code></td>"
            f"<td><code>{html.escape(swap_text)}</code></td>"
            f"<td>{html.escape(leaf.privilege_ring)}</td>"
            f"<td><code>{html.escape(accepted_text)}</code></td>"
            f"<td><code>{html.escape(emitted_text)}</code></td>"
            f"<td><code>{html.escape(forbidden_text)}</code></td>"
            "</tr>"
        )

    node_count = len(manifest.leaves_by_identifier)
    accessible_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Verified {node_count}-Node 2D (Horizontal + Vertical) Closed-Contract Port Matrix</title>
  <style>
    :root {{
      color-scheme: light dark;
    }}
    body {{
      font-family: system-ui, -apple-system, sans-serif;
      background: #0B132B;
      color: #FFFFFF;
      line-height: 1.5;
      margin: 0;
      padding: 1.25rem;
    }}
    .skip-link {{
      display: inline-flex;
      align-items: center;
      min-width: 48px;
      min-height: 48px;
      padding: 0.5rem 1rem;
      background: #6FFFE9;
      color: #0B132B;
      font-weight: 700;
      border-radius: 6px;
      text-decoration: underline;
    }}
    .skip-link:focus-visible {{
      outline: 3px solid #FFFFFF;
      outline-offset: 3px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin-top: 1rem;
    }}
    caption {{
      text-align: left;
      font-size: 1.2rem;
      font-weight: 700;
      margin-bottom: 0.75rem;
      color: #6FFFE9;
    }}
    th, td {{
      border: 1px solid #5BC0BE;
      padding: 0.65rem;
      text-align: left;
      vertical-align: top;
    }}
    thead th {{
      background: #1C2541;
      color: #FFFFFF;
    }}
  </style>
</head>
<body>
  <header>
    <a class="skip-link" href="#main-content">Skip to main content</a>
    <h1>Verified 2D (Horizontal + Vertical) Closed-Contract Architecture &amp; Port Matrix</h1>
  </header>
  <main id="main-content" tabindex="-1">
    <section aria-labelledby="matrix-heading">
      <h2 id="matrix-heading">Complete {node_count}-Node 2D Port &amp; Secret-Isolation Table</h2>
      <table>
        <caption>Every L2 black-box node, its Vertical Abstraction Layer (V0..V5), L1 composite shell, swappable equivalence class, closed ASN.1 input/output wires with AST-computed Shannon bit capacities, and Microsoft Z3-verified forbidden secret boundaries.</caption>
        <thead>
          <tr>
            <th scope="col">Black-Box Node Identifier</th>
            <th scope="col">Vertical Abstraction Layer</th>
            <th scope="col">Parent L1 Composite</th>
            <th scope="col">Swappable Group</th>
            <th scope="col">Privilege Ring</th>
            <th scope="col">Accepted Closed Input Contracts</th>
            <th scope="col">Emitted Closed Output Contracts</th>
            <th scope="col">Z3-Verified Forbidden Secrets</th>
          </tr>
        </thead>
        <tbody>
{chr(10).join(html_rows)}
        </tbody>
      </table>
    </section>
  </main>
</body>
</html>
"""
    return accessible_html, markdown_table_lines


def _build_vertical_abstraction_stack_mermaid(
    manifest: ParsedTopologyManifest,
    shannon_bits: dict[str, float],
) -> tuple[str, list[tuple[str, str, str]], list[str]]:
    from open_contract_verifier.hierarchical_topology_prover import VERTICAL_LAYER_RANK_BY_NAME

    layer_descriptions = {
        "V5_HumanLocalizationAndWcagPresentation": "Layer V5: Human Localization (Beijing/IANA Timezone T7), WCAG 2.2 UI Kernels (Elixir/Phoenix <-> Python) & Accessible Client",
        "V4_EmergentDomainAndAgentApplications": "Layer V4: Emergent Domain Workspaces (Entities, Unified Calendar/Appointments/Alarms) & 9-Slot Glass-Box Agent Pod",
        "V3_CompositionalAlgebraAndRuleCartridges": "Layer V3: Compositional Mathematical Algebras (ACTUS + Peyton Jones/Eber Financial Waterfalls, Zero-Sum Ledger, Quota/Cascade Rules)",
        "V2_UniversalEntityMembraneAndUtcTimeWaist": "Layer V2 (The Narrow Universal Hourglass Waist): Universal Entity, Membrane Port, Hyper-Binding & 0..N Pure-UTC Temporal Attachment Kernel",
        "V1_CryptoPerimeterAndByteStorageLink": "Layer V1: Mutual TLS 1.3 / HTTP 451 Perimeter, Sealed Vault/PKI & Schema-Blind Byte-Cell Storage Sockets (PostgreSQL 19 / C-C++ SQLite 3 / IBM DB2)",
        "V0_ImmutableBootAndSlotSubstrate": "Layer V0: Immutable Boot Watchdog (0555 chattr +i), OpenSSH Signed Slot Supervisor & Air-Gapped Hardware Trust Anchors",
    }
    ordered_layers_top_down = sorted(
        VERTICAL_LAYER_RANK_BY_NAME.keys(),
        key=lambda name: -VERTICAL_LAYER_RANK_BY_NAME[name],
    )

    lines = ["flowchart TB"]
    svg_boxes: list[tuple[str, str, str]] = []
    for layer_name in ordered_layers_top_down:
        members = sorted(
            leaf.node_identifier
            for leaf in manifest.leaves_by_identifier.values()
            if leaf.vertical_layer == layer_name
        )
        horizontal_edges_in_layer = sum(
            1
            for edge in manifest.call_edges
            if edge.membrane_orientation == "HORIZONTAL_PEER_MEMBRANE"
            and manifest.leaves_by_identifier[edge.source_node].vertical_layer == layer_name
        )
        title = layer_descriptions[layer_name]
        lines.append(
            f'  {layer_name}["{_sanitize_mermaid_label(title)} ({len(members)} Nodes · {horizontal_edges_in_layer} Horizontal Peer Wires)"]'
        )
        svg_boxes.append(
            (
                layer_name,
                title,
                f"Black Boxes ({len(members)}): {', '.join(members[:6])}{'...' if len(members) > 6 else ''} · Horizontal Wires: {horizontal_edges_in_layer}",
            )
        )

    grouped_vertical_saps: dict[tuple[str, str], list[str]] = {}
    for edge in manifest.call_edges:
        if edge.membrane_orientation == "VERTICAL_LAYER_SAP":
            src_layer = manifest.leaves_by_identifier[edge.source_node].vertical_layer
            dst_layer = manifest.leaves_by_identifier[edge.target_node].vertical_layer
            bits = shannon_bits[edge.asn1_contract_type]
            label = f"{edge.asn1_contract_type} ({bits:.1f}b)"
            bucket = grouped_vertical_saps.setdefault((src_layer, dst_layer), [])
            if label not in bucket:
                bucket.append(label)

    edge_summaries: list[str] = []
    for (src_layer, dst_layer), sap_contracts in sorted(grouped_vertical_saps.items()):
        preview = " / ".join(sap_contracts[:5]) + (f" (+{len(sap_contracts) - 5} more)" if len(sap_contracts) > 5 else "")
        lines.append(f'  {src_layer} -->|"VERTICAL SAP: {preview}"| {dst_layer}')
        edge_summaries.append(f"VERTICAL SAP {src_layer} -> {dst_layer} : {preview}")

    return "\n".join(lines) + "\n", svg_boxes, edge_summaries


def render_accessible_architecture_diagrams(
    compiled_asn1: CompiledClosedAsn1Specification,
    topology_xml_path: Path,
    output_directory: Path,
    check_existing_outputs: bool = False,
) -> dict[str, Any]:
    """
    Deterministically compiles verified topology + ASN.1 contracts into L0/L1/L2 Mermaid,
    WCAG 2.2 AA/AAA accessible `<svg role="img">` files, and screen-reader HTML/Markdown tables.
    """
    manifest = load_and_validate_topology_manifest(topology_xml_path)
    shannon_bits = compiled_asn1.shannon_bit_capacity_by_type
    node_count = len(manifest.leaves_by_identifier)
    plugin_node_count = sum(
        1
        for leaf in manifest.leaves_by_identifier.values()
        if leaf.parent_composite_identifier == "L1_PluginEcosystem"
    )

    l1_mermaid, l1_boxes, l1_edges = _build_level1_quotient_mermaid(manifest, shannon_bits)
    vstack_mermaid, vstack_boxes, vstack_edges = _build_vertical_abstraction_stack_mermaid(manifest, shannon_bits)
    tower_mermaid, tower_boxes, tower_edges = _build_subgraph_zoom_mermaid(
        manifest,
        shannon_bits,
        {"L1_CellTowerAppliance", "L1_PluginEcosystem", "L1_SqlStorageSubsystem"},
        f"Level 2 Zoom-In: Cell-Tower Appliance (Elixir/Phoenix BEAM and Python), {plugin_node_count} Zero-DDL Pure-Contract Cartridges & External Socket Storage",
    )
    plugin_mermaid, plugin_boxes, plugin_edges = _build_subgraph_zoom_mermaid(
        manifest,
        shannon_bits,
        {"L1_PluginEcosystem"},
        f"Level 2 Zoom-In: Complete {plugin_node_count}-Node Pure-Contract Cartridge Ecosystem & V2 Universal Waist Projections",
    )
    pod_mermaid, pod_boxes, pod_edges = _build_subgraph_zoom_mermaid(
        manifest,
        shannon_bits,
        {"L1_GlassBoxAgentPod"},
        "Level 2 Zoom-In: unchained-agent-harness (Fixed 9-Slot Non-Root UID 1000 Glass-Box GPU Agent Pod)",
    )
    accessible_html, markdown_table_lines = _build_accessible_html_and_markdown_tables(manifest, shannon_bits)

    l1_svg = _render_accessible_box_list_svg(
        "level1-constellation",
        "Level 0 / Level 1 Global Black-Box Constellation & Quotient Shells",
        f"Zoomed-out view of {len(manifest.composites_by_identifier)} composite black-box subsystems ({node_count} L2 nodes) connected strictly by decoupled closed ITU-T ASN.1 contracts.",
        l1_boxes,
        l1_edges,
    )
    vstack_svg = _render_accessible_box_list_svg(
        "level1-vertical-stack",
        "Six-Layer Vertical Abstraction Stack (V5 -> V0) & Universal Entity/Time Hourglass Waist (V2)",
        "OS/Networking-style vertical contract boundaries (VERTICAL_LAYER_SAP) and horizontal peer isolation membranes (HORIZONTAL_PEER_MEMBRANE) verified across all 6 layers.",
        vstack_boxes,
        vstack_edges,
    )
    tower_svg = _render_accessible_box_list_svg(
        "level2-cell-tower",
        f"Level 2 Zoom-In: Cell-Tower Appliance, {plugin_node_count} Zero-DDL Cartridges & External Socket Storage",
        "Internal L2 sub-graph showing T0..T8 Cell-Tower nodes (Elixir/Phoenix BEAM and Python + V2 Universal Entity/UTC Waist T5/T8 + V5 Timezone T7), V3/V4 cartridges, and V1 storage sockets (0 C NIFs).",
        tower_boxes,
        tower_edges,
    )
    plugin_svg = _render_accessible_box_list_svg(
        "level2-plugin-ecosystem",
        f"Level 2 Zoom-In: Complete {plugin_node_count}-Node V3/V4 Cartridge Ecosystem Over V2 Universal Entity Waist",
        "Zoomed-in view of V3 Algebraic Cartridges (ACTUS Financial Waterfalls, Zero-Sum Ledger, Quota/Cascade) and V4 Emergent Workspaces (Entities, Multi-Window Appointments & Alarms) over V2 T5/T8.",
        plugin_boxes,
        plugin_edges,
    )
    pod_svg = _render_accessible_box_list_svg(
        "level2-glass-box-pod",
        "Level 2 Zoom-In: unchained-agent-harness Fixed 9-Slot Glass-Box GPU Agent Pod",
        "Internal L2 sub-graph showing P1..P9B Pod black boxes with zero cloud billing keys, server-side V2 constrained pathlen:0 serverAuth IP leaf signing (0 browser CSR JS), and disjoint P8/P9 MCP/search planes.",
        pod_boxes,
        pod_edges,
    )

    architecture_atlas_markdown = "\n".join(
        [
            "# Auto-Generated 2D (Horizontal + Vertical) Multi-Layer (`L0 -> L1 -> V5..V0 -> L2`) Closed-Contract Architecture Atlas",
            "",
            "*Deterministically compiled by `open-contract-verifier render-diagrams` from verified `.asn` & 2D topology XML (`0` manual edits, `WCAG 2.2 AA/AAA` screen-reader accessible).*",
            "",
            "## 1. `Level 0 / Level 1` — Zoomed-Out Composite Black-Box Constellation",
            "",
            "```mermaid",
            l1_mermaid.strip(),
            "```",
            "",
            "Accessible Vector Diagram: [level1_constellation.svg](level1_constellation.svg)",
            "",
            "## 2. `Vertical Dimension (V5 -> V0)` — Six-Layer OS/Networking Abstraction Stack & `V2` Universal Entity/Time Hourglass Waist",
            "",
            "```mermaid",
            vstack_mermaid.strip(),
            "```",
            "",
            "Accessible Vector Diagram: [level1_vertical_abstraction_stack.svg](level1_vertical_abstraction_stack.svg)",
            "",
            "## 3. `Level 2` Zoom-In #1 — Inside `unchained-agent-harness` (Fixed 9-Slot Non-Root UID 1000 Glass-Box GPU Agent Pod)",
            "",
            "```mermaid",
            pod_mermaid.strip(),
            "```",
            "",
            "Accessible Vector Diagram: [level2_glass_box_agent_pod.svg](level2_glass_box_agent_pod.svg)",
            "",
            "## 4. `Level 2` Zoom-In #2 — Inside Cell-Tower Appliance, `V2` Universal Waist, `V3/V4` Cartridges & `V1` External Socket Storage",
            "",
            "```mermaid",
            tower_mermaid.strip(),
            "```",
            "",
            "Accessible Vector Diagram: [level2_cell_tower_plugins_storage.svg](level2_cell_tower_plugins_storage.svg)",
            "",
            f"## 5. `Level 2` Zoom-In #3 — Complete {plugin_node_count}-Node `V3/V4` Cartridge Ecosystem Over `V2` Universal Waist",
            "",
            "```mermaid",
            plugin_mermaid.strip(),
            "```",
            "",
            "Accessible Vector Diagram: [level2_plugin_ecosystem_contracts.svg](level2_plugin_ecosystem_contracts.svg)",
            "",
            f"## 6. Screen-Reader-Accessible Complete {node_count}-Node 2D Port & Secret-Isolation Matrix",
            "",
            "Standalone HTML WCAG 2.2 Matrix: [accessible_port_adjacency_matrix.html](accessible_port_adjacency_matrix.html)",
            "",
            *markdown_table_lines,
            "",
        ]
    )

    rendered_files: dict[str, str] = {
        "level1_constellation.mmd": l1_mermaid,
        "level1_constellation.svg": l1_svg,
        "level1_vertical_abstraction_stack.mmd": vstack_mermaid,
        "level1_vertical_abstraction_stack.svg": vstack_svg,
        "level2_cell_tower_plugins_storage.mmd": tower_mermaid,
        "level2_cell_tower_plugins_storage.svg": tower_svg,
        "level2_plugin_ecosystem_contracts.mmd": plugin_mermaid,
        "level2_plugin_ecosystem_contracts.svg": plugin_svg,
        "level2_glass_box_agent_pod.mmd": pod_mermaid,
        "level2_glass_box_agent_pod.svg": pod_svg,
        "accessible_port_adjacency_matrix.html": accessible_html,
        "ARCHITECTURE_DIAGRAMS.md": architecture_atlas_markdown,
    }

    for relative_name, file_content in rendered_files.items():
        target_path = output_directory / relative_name
        if check_existing_outputs:
            if not target_path.exists():
                raise ClosedContractViolationError(f"Missing rendered diagram artifact: {target_path}")
            if target_path.read_text(encoding="utf-8") != file_content:
                raise ClosedContractViolationError(
                    f"Diagram drift detected in {target_path}; re-run `open-contract-verifier render-diagrams`."
                )
        else:
            target_path.parent.mkdir(parents=True, exist_ok=True)
            target_path.write_text(file_content, encoding="utf-8")

    return {
        "output_directory": str(output_directory),
        "rendered_file_count": len(rendered_files),
        "rendered_files": sorted(rendered_files.keys()),
    }
