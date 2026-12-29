"""Comprehensive positive and adversarial negative test suite for `open-contract-verifier`."""

from __future__ import annotations

from pathlib import Path
import pytest

from open_contract_verifier import (
    CanonicalBijectionCodec,
    ClosedContractViolationError,
    compile_closed_asn1_specification,
    render_accessible_architecture_diagrams,
    verify_and_compile_deontic_legal_perimeter,
    verify_bidirectional_lenses_and_projections,
    verify_closed_xml_schema_without_wildcards,
    verify_hierarchical_black_box_topology,
    verify_plugin_ecosystem_private_state_disjointness,
    verify_plugin_manifest_and_contracts,
    verify_smtlib2_proof_module,
)
from open_contract_verifier.command_line_interface import run_command_line_interface


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
CONTRACTS_DIRECTORY = REPOSITORY_ROOT / "contracts"


def test_complete_reference_system_passes_all_subgates(tmp_path: Path) -> None:
    diagrams_output = tmp_path / "rendered_diagrams"
    exit_code = run_command_line_interface(
        [
            "check-all",
            "--contracts-dir",
            str(CONTRACTS_DIRECTORY),
            "--diagrams-dir",
            str(diagrams_output),
        ]
    )
    assert exit_code == 0
    assert (diagrams_output / "ARCHITECTURE_DIAGRAMS.md").exists()
    assert (diagrams_output / "level1_constellation.svg").exists()
    assert (diagrams_output / "level2_glass_box_agent_pod.svg").exists()
    assert (diagrams_output / "level2_cell_tower_plugins_storage.svg").exists()
    assert (diagrams_output / "level2_plugin_ecosystem_contracts.svg").exists()
    assert (diagrams_output / "accessible_port_adjacency_matrix.html").exists()

    # Verify `--check` mode succeeds with zero drift
    compiled_spec = compile_closed_asn1_specification(
        (CONTRACTS_DIRECTORY / "MainframeClosedSystemContracts.asn").read_text(encoding="utf-8")
    )
    assert compiled_spec.total_types_compiled == 83
    render_accessible_architecture_diagrams(
        compiled_spec,
        CONTRACTS_DIRECTORY / "system_topology_35_nodes.xml",
        diagrams_output,
        check_existing_outputs=True,
    )


def test_rejects_asn1_extension_wildcard_unbounded_fields_and_direct_contract_coupling() -> None:
    wildcard_asn1 = """
    IllegalWildcardModule DEFINITIONS AUTOMATIC TAGS ::= BEGIN
        OpenPacket ::= SEQUENCE {
            identifier INTEGER (1..10),
            ...
        }
    END
    """
    with pytest.raises(ClosedContractViolationError):
        compile_closed_asn1_specification(wildcard_asn1)

    unbounded_integer_asn1 = """
    IllegalUnboundedModule DEFINITIONS AUTOMATIC TAGS ::= BEGIN
        UnboundedPacket ::= SEQUENCE {
            unboundedCounter INTEGER
        }
    END
    """
    with pytest.raises(ClosedContractViolationError):
        compile_closed_asn1_specification(unbounded_integer_asn1)

    directly_coupled_contracts_asn1 = """
    IllegalCouplingModule DEFINITIONS AUTOMATIC TAGS ::= BEGIN
        InnerContractClosed ::= SEQUENCE {
            innerIdentifier INTEGER (1..10)
        }
        OuterCoupledContractClosed ::= SEQUENCE {
            outerIdentifier INTEGER (1..10),
            directlyEmbeddedInner InnerContractClosed
        }
    END
    """
    with pytest.raises(ClosedContractViolationError, match="Illegal direct coupling between contracts"):
        compile_closed_asn1_specification(directly_coupled_contracts_asn1)


def test_rejects_xsd11_open_content_and_xs_any_wildcards() -> None:
    open_content_xsd = """<?xml version="1.0" encoding="UTF-8"?>
    <xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
      <xs:element name="OpenRecord">
        <xs:complexType>
          <xs:openContent mode="interleave">
            <xs:any processContents="lax"/>
          </xs:openContent>
          <xs:sequence>
            <xs:element name="title" type="xs:string"/>
          </xs:sequence>
        </xs:complexType>
      </xs:element>
    </xs:schema>
    """
    with pytest.raises(ClosedContractViolationError):
        verify_closed_xml_schema_without_wildcards(open_content_xsd)


def test_canonical_bijection_blocks_trailing_bytes_and_unknown_keys() -> None:
    asn1_text = (CONTRACTS_DIRECTORY / "MainframeClosedSystemContracts.asn").read_text(encoding="utf-8")
    der_codec = CanonicalBijectionCodec(asn1_text, "der")
    jer_codec = CanonicalBijectionCodec(asn1_text, "jer")

    valid_grocery = {
        "recordIdentifier": "record_12345678",
        "itemName": "Almonds",
        "quantityUnits": 2,
        "purchaseStatus": "needed",
    }
    encoded_der = der_codec.encode_canonical("GroceryItemClosedVersion1", valid_grocery)
    assert der_codec.decode_with_canonical_bijection("GroceryItemClosedVersion1", encoded_der) == valid_grocery

    with pytest.raises(ClosedContractViolationError):
        der_codec.decode_with_canonical_bijection("GroceryItemClosedVersion1", encoded_der + b"COVERT_BYTES")

    with pytest.raises(Exception):
        jer_codec.decode_with_canonical_bijection(
            "GroceryItemClosedVersion1",
            b'{"recordIdentifier":"record_12345678","itemName":"Almonds","quantityUnits":2,"purchaseStatus":"needed","extra":1}',
        )


def test_bidirectional_lens_prover_catches_vacuous_premises_and_broken_getput() -> None:
    lens_files = sorted((CONTRACTS_DIRECTORY / "lenses").glob("*.smt2"))
    report = verify_bidirectional_lenses_and_projections(lens_files)
    assert report["total_lenses_and_projections_proven"] == 5

    theory_files = sorted((CONTRACTS_DIRECTORY / "theories").glob("*.smt2"))
    theory_report = verify_bidirectional_lenses_and_projections(theory_files)
    assert theory_report["total_lenses_and_projections_proven"] == 7

    compiled_spec = compile_closed_asn1_specification(
        (CONTRACTS_DIRECTORY / "MainframeClosedSystemContracts.asn").read_text(encoding="utf-8")
    )
    plugin_manifests = sorted((CONTRACTS_DIRECTORY / "plugins").glob("*.xml"))
    assert len(plugin_manifests) == 6
    for manifest_file in plugin_manifests:
        manifest_report = verify_plugin_manifest_and_contracts(
            manifest_file,
            precompiled_asn1=compiled_spec,
        )
        assert manifest_report["requests_raw_database_url"] is False
        assert manifest_report["permits_open_wildcard_fields"] is False
        assert manifest_report["wcag22_accessible_labels_complete"] is True
        assert manifest_report["zero_vault_uri_grants"] is True
        assert manifest_report["strict_self_contained_private_grants"] is True

    disjointness_report = verify_plugin_ecosystem_private_state_disjointness(plugin_manifests)
    assert disjointness_report["zero_shared_private_contracts"] is True

    vacuous_smt2 = """
    (set-logic ALL)
    (declare-const impossible_number Int)
    (assert (> impossible_number 10))
    (assert (< impossible_number 5))
    ;; [NEGATED_CONJECTURE_BEGIN]
    (assert (= impossible_number 99))
    (check-sat)
    """
    with pytest.raises(ClosedContractViolationError, match="Vacuous/contradictory premises"):
        verify_smtlib2_proof_module(vacuous_smt2, "vacuous_test.smt2")

    good_lens_text = (CONTRACTS_DIRECTORY / "lenses" / "GroceryV1ToV2Lens.smt2").read_text(encoding="utf-8")
    broken_getput_lens = good_lens_text.replace(
        "(version_2_aisle_classification stored_version_2)",
        "Uncategorized",
    )
    with pytest.raises(ClosedContractViolationError, match="Counterexample found"):
        verify_smtlib2_proof_module(broken_getput_lens, "broken_getput.smt2")


def test_topology_prover_catches_deadlock_cycle_key_leak_cnif_baking_and_p8_p9_bridge(tmp_path: Path) -> None:
    compiled_spec = compile_closed_asn1_specification(
        (CONTRACTS_DIRECTORY / "MainframeClosedSystemContracts.asn").read_text(encoding="utf-8")
    )
    base_topology_xml = (CONTRACTS_DIRECTORY / "system_topology_35_nodes.xml").read_text(encoding="utf-8")

    # 1. Inject synchronous RPC deadlock cycle (`P7 -> P5A` SYNC_BLOCKING_RPC while `P5A -> P7` is SYNC_BLOCKING_RPC)
    deadlock_xml = base_topology_xml.replace(
        "</ContractEdges>",
        '  <ContractEdge edgeIdentifier="IllegalDeadlock" sourceNode="P7_WorkspaceSandbox_OpenTerminal" '
        'targetNode="P5A_GlassBoxUi_OpenWebUI" asn1ContractType="GlassBoxAgentRpcPacketClosed" '
        'interactionMode="SYNC_BLOCKING_RPC"/>\n  </ContractEdges>',
    )
    deadlock_path = tmp_path / "deadlock_topology.xml"
    deadlock_path.write_text(deadlock_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="Circular-wait deadlock cycle"):
        verify_hierarchical_black_box_topology(compiled_spec, deadlock_path)

    # 2. Inject `PodServerOnlyIssuerKey` onto `V1 -> T3` edge -> Z3 catches multi-hop leak to `EXT_RunpodCloudApi`!
    leaked_issuer_xml = base_topology_xml.replace(
        "<OriginInjectedSecret>MasterRunpodApiKey</OriginInjectedSecret>",
        "<OriginInjectedSecret>MasterRunpodApiKey</OriginInjectedSecret>\n"
        "      <OriginInjectedSecret>PodServerOnlyIssuerKey</OriginInjectedSecret>",
    )
    leaked_issuer_path = tmp_path / "leaked_issuer_topology.xml"
    leaked_issuer_path.write_text(leaked_issuer_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="PodServerOnlyIssuerKey"):
        verify_hierarchical_black_box_topology(compiled_spec, leaked_issuer_path)

    # 3. Inject illegal `P8 -> P9A` private-MCP-to-public-search bridge -> caught immediately!
    p8_p9_bridge_xml = base_topology_xml.replace(
        "</ContractEdges>",
        '  <ContractEdge edgeIdentifier="IllegalMcpSearchBridge" sourceNode="P8_DynamicMcpBus_Mcpo" '
        'targetNode="P9A_WebSearch_Ddgs" asn1ContractType="GlassBoxAgentRpcPacketClosed" '
        'interactionMode="SYNC_BLOCKING_RPC"/>\n  </ContractEdges>',
    )
    p8_p9_path = tmp_path / "p8_p9_bridge.xml"
    p8_p9_path.write_text(p8_p9_bridge_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="P8 -> P9"):
        verify_hierarchical_black_box_topology(compiled_spec, p8_p9_path)

    # 4. Inject illegal direct `Plugin -> Plugin` bypass (`G2 -> G5` bypassing T5/T8) -> caught immediately!
    plugin_bypass_xml = base_topology_xml.replace(
        "</ContractEdges>",
        '  <ContractEdge edgeIdentifier="IllegalPluginToPluginBypass" '
        'sourceNode="G2_MembraneRelationshipsAndSubcontracts" '
        'targetNode="G5_PureUtcCalendarAndSeriesView" '
        'asn1ContractType="TimelineEventClosed" '
        'interactionMode="SYNC_BLOCKING_RPC"/>\n  </ContractEdges>',
    )
    plugin_bypass_path = tmp_path / "plugin_bypass.xml"
    plugin_bypass_path.write_text(plugin_bypass_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="Plugin -> Plugin"):
        verify_hierarchical_black_box_topology(compiled_spec, plugin_bypass_path)

    # 5. Inject illegal direct `Plugin -> SQL` bypass (`G4 -> S1A` bypassing Data Broker `T5`) -> caught immediately!
    sql_bypass_xml = base_topology_xml.replace(
        "</ContractEdges>",
        '  <ContractEdge edgeIdentifier="IllegalPluginToSqlBypass" '
        'sourceNode="G4_ZeroSumMultiCurrencyLedger" '
        'targetNode="S1A_StorageSocketDaemon_PostgreSQL19" '
        'asn1ContractType="LedgerJournalEntryClosed" '
        'interactionMode="SYNC_BLOCKING_RPC"/>\n  </ContractEdges>',
    )
    sql_bypass_path = tmp_path / "sql_bypass.xml"
    sql_bypass_path.write_text(sql_bypass_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="Plugin -> SQL"):
        verify_hierarchical_black_box_topology(compiled_spec, sql_bypass_path)

    # 6. Inject illegal direct `OperationalKernel (T4A) -> SQL Storage (S1B)` in-process C NIF coupling -> caught immediately!
    cnif_baked_db_xml = base_topology_xml.replace(
        "</ContractEdges>",
        '  <ContractEdge edgeIdentifier="IllegalBeamInProcessSqliteCnif" '
        'sourceNode="T4A_OperationalKernel_BEAM" '
        'targetNode="S1B_StorageSocketDaemon_SQLite3Wal" '
        'asn1ContractType="StorageSocketRpcRequestClosed" '
        'interactionMode="SYNC_BLOCKING_RPC"/>\n  </ContractEdges>',
    )
    cnif_path = tmp_path / "cnif_baked_db_topology.xml"
    cnif_path.write_text(cnif_baked_db_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="zero in-process C NIFs"):
        verify_hierarchical_black_box_topology(compiled_spec, cnif_path)

    # 7. Law 5: Inject cross-plugin private-contract tentacle EVEN via T5 (`T5 -> G5` reading `EntityNodeClosed`) -> caught immediately!
    cross_plugin_private_tentacle_xml = base_topology_xml.replace(
        "</ContractEdges>",
        '  <ContractEdge edgeIdentifier="IllegalCalendarPrivateTentacleIntoEntities" '
        'sourceNode="T5_ClosedContractDataBrokerAndLenses" '
        'targetNode="G5_PureUtcCalendarAndSeriesView" '
        'asn1ContractType="EntityNodeClosed" '
        'interactionMode="SYNC_BLOCKING_RPC"/>\n  </ContractEdges>',
    )
    tentacle_path = tmp_path / "private_tentacle_topology.xml"
    tentacle_path.write_text(cross_plugin_private_tentacle_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="Black-Box Encapsulation Breach"):
        verify_hierarchical_black_box_topology(compiled_spec, tentacle_path)


def test_plugin_verifier_rejects_database_url_wildcards_vault_uris_and_cross_plugin_private_grants(
    tmp_path: Path,
) -> None:
    valid_plugin_path = CONTRACTS_DIRECTORY / "plugins" / "sample_grocery_version1_plugin.xml"
    valid_xml = valid_plugin_path.read_text(encoding="utf-8")

    for bad_replacement in (
        ('requestsRawDatabaseUrl="false"', 'requestsRawDatabaseUrl="true"'),
        ('permitsOpenWildcardFields="false"', 'permitsOpenWildcardFields="true"'),
        ('wcag22AccessibleLabelsComplete="true"', 'wcag22AccessibleLabelsComplete="false"'),
        ('targetContractUri="urn:cell-tower:contract:grocery-item"', 'targetContractUri="urn:cell-tower:vault:passkey-secrets"'),
        # Law 5: Plugin tries to grant itself read access to another plugin's private contract (`entity-node`)!
        ('targetContractUri="urn:cell-tower:contract:grocery-item"', 'targetContractUri="urn:cell-tower:contract:entity-node"'),
    ):
        bad_manifest = tmp_path / "bad_plugin.xml"
        bad_manifest.write_text(valid_xml.replace(*bad_replacement), encoding="utf-8")
        with pytest.raises(ClosedContractViolationError):
            verify_plugin_manifest_and_contracts(bad_manifest)

    # Law 5: Plugin tries to smuggle a private ASN.1 record across `<EmitsNeutralBoundaryPort>` -> rejected!
    smuggled_private_port_xml = valid_xml.replace(
        "</PluginManifest>",
        '  <EmitsNeutralBoundaryPort boundaryPortUri="urn:cell-tower:port:artifact-descriptor" '
        'portVersion="1.0.0" asn1PortTypeName="EntityNodeClosed" '
        'verifiedProjectionMorphism="BlackBoxNeutralPortDecouplingAndLinkIntegrity.smt2"/>\n</PluginManifest>',
    )
    smuggled_manifest = tmp_path / "smuggled_private_port.xml"
    smuggled_manifest.write_text(smuggled_private_port_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="non-neutral private ASN.1 type"):
        verify_plugin_manifest_and_contracts(smuggled_manifest)

    # Law 5: Two distinct plugins try to register the same private contract -> rejected!
    duplicate_owner_xml = valid_xml.replace(
        'pluginIdentifier="grocery-checklist-version1"',
        'pluginIdentifier="rogue-second-grocery-owner"',
    )
    rogue_manifest = tmp_path / "rogue_duplicate_owner.xml"
    rogue_manifest.write_text(duplicate_owner_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError, match="Black-Box Encapsulation Breach"):
        verify_plugin_ecosystem_private_state_disjointness([valid_plugin_path, rogue_manifest])


def test_deontic_legal_prover_allows_new_subsidiary_and_catches_conflicting_exemption(tmp_path: Path) -> None:
    core_smt2 = CONTRACTS_DIRECTORY / "legal" / "core-contract.smt2"
    base_overlay_xml = (CONTRACTS_DIRECTORY / "legal" / "banned-entities-overlay.xml").read_text(encoding="utf-8")

    # 1. Valid 3-line adopter extension adding a newly acquired subsidiary passes and compiles cleanly
    extended_overlay_xml = base_overlay_xml.replace(
        "</BannedPrimaryEntity>",
        '  <AcquiredOrAffiliatedEntity entityIdentifier="NewlyAcquiredChipSub_2027" '
        'legalDisplayName="Newly Acquired Chip Subsidiary 2027" '
        'relationshipKind="acquired_subsidiary"/>\n  </BannedPrimaryEntity>',
    )
    extended_overlay_path = tmp_path / "extended_overlay.xml"
    extended_overlay_path.write_text(extended_overlay_xml, encoding="utf-8")
    compiled_dir = tmp_path / "compiled_perimeter"

    report = verify_and_compile_deontic_legal_perimeter(
        core_smt2,
        extended_overlay_path,
        output_directory=compiled_dir,
    )
    assert "NewlyAcquiredChipSub_2027" in report["L6_verified_disqualified_overlay_entities"]
    assert all(report["L7_clause_necessity_zero_dead_clauses"].values())
    assert "Newly Acquired Chip Subsidiary 2027" in (compiled_dir / "LEGAL_CONTRACT.md").read_text(encoding="utf-8")

    # 2. Buggy adopter exemption permitting a disqualified entity creates a Deontic contradiction -> caught by Z3!
    contradictory_overlay_xml = base_overlay_xml.replace(
        "</BannedEntitiesOverlay>",
        '  <CustomDeonticSmtlib2Assertion assertionIdentifier="BuggyPartnerExemption">'
        "(assert (deontic_permitted Anthropic_PBC ConductCrawlOrScrape))"
        "</CustomDeonticSmtlib2Assertion>\n</BannedEntitiesOverlay>",
    )
    contradictory_path = tmp_path / "contradictory_overlay.xml"
    contradictory_path.write_text(contradictory_overlay_xml, encoding="utf-8")
    with pytest.raises(ClosedContractViolationError):
        verify_and_compile_deontic_legal_perimeter(core_smt2, contradictory_path)
