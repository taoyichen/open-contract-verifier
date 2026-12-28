"""Deontic SMT-LIB v2 legal contract prover (L1..L8, single-clause ablation) and deterministic HTTP 451 / TDM compiler."""

from __future__ import annotations

from dataclasses import dataclass
import ipaddress
import json
from pathlib import Path
import re
from typing import Any

import lxml.etree as xml_element_tree
import xmlschema
import z3

from open_contract_verifier.closed_contract_compiler import (
    ClosedContractViolationError,
    verify_closed_xml_schema_without_wildcards,
)


SCHEMAS_DIRECTORY = Path(__file__).resolve().parent / "schemas"
REQUIRED_CLAUSE_IDENTIFIERS = (
    "CLAUSE_1",
    "CLAUSE_2",
    "CLAUSE_3",
    "CLAUSE_4",
    "CLAUSE_5",
    "CLAUSE_6",
)


@dataclass(frozen=True)
class AffiliatedEntityEntry:
    entity_identifier: str
    legal_display_name: str
    relationship_kind: str


@dataclass(frozen=True)
class BannedPrimaryEntityEntry:
    entity_identifier: str
    legal_display_name: str
    disqualification_reason: str
    autonomous_system_numbers: tuple[int, ...]
    ipv4_cidr_prefixes: tuple[str, ...]
    ipv6_cidr_prefixes: tuple[str, ...]
    banned_crawler_user_agents: tuple[str, ...]
    banned_model_or_package_tokens: tuple[str, ...]
    affiliated_entities: tuple[AffiliatedEntityEntry, ...]


@dataclass(frozen=True)
class ParsedBannedEntitiesOverlay:
    overlay_version: str
    legal_notice_safe_harbor_paths: tuple[str, ...]
    primary_entities: tuple[BannedPrimaryEntityEntry, ...]
    custom_smtlib2_assertions: tuple[tuple[str, str], ...]


def load_and_validate_banned_entities_overlay(overlay_xml_path: Path) -> ParsedBannedEntitiesOverlay:
    """Validates `banned-entities-overlay.xml` against the closed XSD 1.1 schema and normalizes CIDR prefixes."""
    schema_path = SCHEMAS_DIRECTORY / "banned_entities_overlay_closed.xsd"
    schema_text = schema_path.read_text(encoding="utf-8")
    verify_closed_xml_schema_without_wildcards(schema_text)
    overlay_schema = xmlschema.XMLSchema11(schema_text)

    xml_text = overlay_xml_path.read_text(encoding="utf-8")
    try:
        overlay_schema.validate(xml_text)
    except xmlschema.XMLSchemaException as validation_error:
        raise ClosedContractViolationError(
            f"Banned entities overlay XML failed closed XSD 1.1 validation: {validation_error}"
        ) from validation_error

    root_element = xml_element_tree.fromstring(xml_text.encode("utf-8"))
    namespace_map = {"ov": "urn:open-research-perimeter:banned-entities-overlay:1.0"}
    safe_harbor_paths = tuple(
        path_token.strip()
        for path_token in str(root_element.attrib["legalNoticeSafeHarborPaths"]).split(",")
        if path_token.strip()
    )

    primary_entities: list[BannedPrimaryEntityEntry] = []
    for entity_element in root_element.xpath("ov:BannedPrimaryEntity", namespaces=namespace_map):
        ipv4_prefixes: list[str] = []
        for cidr_element in entity_element.xpath("ov:Ipv4CidrPrefix", namespaces=namespace_map):
            raw_cidr = str(cidr_element.text).strip()
            parsed_network = ipaddress.IPv4Network(raw_cidr, strict=False)
            ipv4_prefixes.append(str(parsed_network))

        ipv6_prefixes: list[str] = []
        for cidr_element in entity_element.xpath("ov:Ipv6CidrPrefix", namespaces=namespace_map):
            raw_cidr = str(cidr_element.text).strip()
            parsed_network = ipaddress.IPv6Network(raw_cidr, strict=False)
            ipv6_prefixes.append(str(parsed_network))

        affiliated_entries = tuple(
            AffiliatedEntityEntry(
                entity_identifier=str(child_element.attrib["entityIdentifier"]),
                legal_display_name=str(child_element.attrib["legalDisplayName"]),
                relationship_kind=str(child_element.attrib["relationshipKind"]),
            )
            for child_element in entity_element.xpath("ov:AcquiredOrAffiliatedEntity", namespaces=namespace_map)
        )

        primary_entities.append(
            BannedPrimaryEntityEntry(
                entity_identifier=str(entity_element.attrib["entityIdentifier"]),
                legal_display_name=str(entity_element.attrib["legalDisplayName"]),
                disqualification_reason=str(entity_element.attrib["disqualificationReason"]),
                autonomous_system_numbers=tuple(
                    int(str(asn_element.text).strip())
                    for asn_element in entity_element.xpath("ov:AutonomousSystemNumber", namespaces=namespace_map)
                ),
                ipv4_cidr_prefixes=tuple(dict.fromkeys(ipv4_prefixes)),
                ipv6_cidr_prefixes=tuple(dict.fromkeys(ipv6_prefixes)),
                banned_crawler_user_agents=tuple(
                    str(agent_element.text).strip()
                    for agent_element in entity_element.xpath("ov:BannedCrawlerUserAgent", namespaces=namespace_map)
                    if agent_element.text
                ),
                banned_model_or_package_tokens=tuple(
                    str(token_element.text).strip()
                    for token_element in entity_element.xpath("ov:BannedModelOrPackageToken", namespaces=namespace_map)
                    if token_element.text
                ),
                affiliated_entities=affiliated_entries,
            )
        )

    custom_assertions = tuple(
        (
            str(assertion_element.attrib["assertionIdentifier"]),
            str(assertion_element.text or "").strip(),
        )
        for assertion_element in root_element.xpath("ov:CustomDeonticSmtlib2Assertion", namespaces=namespace_map)
    )

    return ParsedBannedEntitiesOverlay(
        overlay_version=str(root_element.attrib["overlayVersion"]),
        legal_notice_safe_harbor_paths=safe_harbor_paths,
        primary_entities=tuple(primary_entities),
        custom_smtlib2_assertions=custom_assertions,
    )


def _split_tagged_core_contract_smt2(core_contract_smt2_text: str) -> tuple[str, dict[str, str]]:
    """Extracts the declaration preamble and each tagged `[CLAUSE_N_BEGIN]..[CLAUSE_N_END]` block."""
    first_clause_position = core_contract_smt2_text.find(";; [CLAUSE_1_BEGIN]")
    if first_clause_position < 0:
        raise ClosedContractViolationError("core-contract.smt2 must mark clauses with `;; [CLAUSE_1_BEGIN]`..`[CLAUSE_6_END]`.")
    preamble_smt2 = core_contract_smt2_text[:first_clause_position].strip()

    clauses_by_identifier: dict[str, str] = {}
    for clause_identifier in REQUIRED_CLAUSE_IDENTIFIERS:
        pattern = re.compile(
            rf";;\s*\[{clause_identifier}_BEGIN\](.*?);;\s*\[{clause_identifier}_END\]",
            re.DOTALL,
        )
        match = pattern.search(core_contract_smt2_text)
        if not match:
            raise ClosedContractViolationError(f"Missing tagged block `[{clause_identifier}]` in core-contract.smt2.")
        clauses_by_identifier[clause_identifier] = match.group(1).strip()

    return preamble_smt2, clauses_by_identifier


def _compile_overlay_to_smtlib2_facts(overlay: ParsedBannedEntitiesOverlay) -> str:
    """Compiles `banned-entities-overlay.xml` entities, subsidiaries, and custom assertions into SMT-LIB v2 facts."""
    smt_lines: list[str] = [";; Compiled Adopter Overlay Schedule Facts"]
    declared_constants: set[str] = set()

    for primary_entity in overlay.primary_entities:
        if primary_entity.entity_identifier not in declared_constants:
            declared_constants.add(primary_entity.entity_identifier)
            smt_lines.append(f"(declare-const {primary_entity.entity_identifier} LegalEntity)")
        smt_lines.append(f"(assert (listed_in_adopter_blacklist_overlay {primary_entity.entity_identifier}))")

        for affiliated_entity in primary_entity.affiliated_entities:
            if affiliated_entity.entity_identifier not in declared_constants:
                declared_constants.add(affiliated_entity.entity_identifier)
                smt_lines.append(f"(declare-const {affiliated_entity.entity_identifier} LegalEntity)")
            smt_lines.append(
                f"(assert (corporate_collaborator_machine_or_model_link "
                f"{affiliated_entity.entity_identifier} {primary_entity.entity_identifier}))"
            )

    for assertion_identifier, assertion_body in overlay.custom_smtlib2_assertions:
        if assertion_body:
            smt_lines.append(f";; Custom adopter assertion: {assertion_identifier}")
            smt_lines.append(assertion_body)

    return "\n".join(smt_lines)


def verify_and_compile_deontic_legal_perimeter(
    core_contract_smt2_path: Path,
    overlay_xml_path: Path,
    output_directory: Path | None = None,
    check_existing_outputs: bool = False,
) -> dict[str, Any]:
    """
    Executes Gate G_CONTRACT.5 (`L0`..`L8` Deontic theorem proving + single-clause
    ablation + adopter overlay verification) and deterministically compiles prose,
    W3C TDM, `robots.txt`, `ai.txt`, multi-stack `HTTP 451` firewalls, and Git guards.
    """
    core_smt2_text = core_contract_smt2_path.read_text(encoding="utf-8")
    preamble_smt2, clauses_by_id = _split_tagged_core_contract_smt2(core_smt2_text)
    overlay = load_and_validate_banned_entities_overlay(overlay_xml_path)
    overlay_facts_smt2 = _compile_overlay_to_smtlib2_facts(overlay)

    full_theory_smt2 = (
        preamble_smt2
        + "\n\n"
        + "\n\n".join(clauses_by_id[clause_id] for clause_id in REQUIRED_CLAUSE_IDENTIFIERS)
        + "\n\n"
        + overlay_facts_smt2
    )

    # L0: Open-Researcher & Self-Hosted Open-Model Safe-Harbor Witness (`SAT`)
    witness_solver = z3.Solver()
    witness_solver.from_string(
        full_theory_smt2
        + """
        (declare-const open_human_researcher LegalEntity)
        (declare-const self_hosted_open_model LegalEntity)
        (assert (not (disqualified_entity open_human_researcher)))
        (assert (not (disqualified_entity self_hosted_open_model)))
        (assert (deontic_permitted open_human_researcher ConductExecuteOrModify))
        (assert (deontic_permitted self_hosted_open_model ConductSyntheticDistillation))
        (assert (not (in_contract_breach open_human_researcher)))
        """
    )
    if witness_solver.check() != z3.sat:
        raise ClosedContractViolationError(
            "Deontic Legal Contract failed L0 Open-Researcher Safe-Harbor Witness (`UNSAT`/contradictory theory)!"
        )

    # L1..L5: Universal Safety & Anti-Enclosure Negations (`UNSAT` required for every theorem!)
    safety_conjecture_negations: dict[str, str] = {
        "L1_ZeroDeonticContradictions": """
            (declare-const arbitrary_actor LegalEntity)
            (declare-const arbitrary_conduct ConductCategory)
            (assert (and (deontic_permitted arbitrary_actor arbitrary_conduct)
                         (deontic_prohibited arbitrary_actor arbitrary_conduct)))
        """,
        "L2_ZeroMultiHopCorporateSubsidiaryCollaboratorMachineModelLoophole": """
            (declare-const enclosure_corporation LegalEntity)
            (declare-const acquired_subsidiary LegalEntity)
            (declare-const third_party_contractor_cluster LegalEntity)
            (assert (or (restricts_ai_or_distillation_research enclosure_corporation)
                        (scrapes_asymmetrically_without_open_download enclosure_corporation)))
            (assert (corporate_collaborator_machine_or_model_link acquired_subsidiary enclosure_corporation))
            (assert (corporate_collaborator_machine_or_model_link third_party_contractor_cluster acquired_subsidiary))
            (assert (deontic_permitted third_party_contractor_cluster ConductCrawlOrScrape))
        """,
        "L3_ZeroForkTeacherStudentSyntheticDistillationLoophole": """
            (declare-const covered_repository CoveredArtifact)
            (declare-const intermediate_teacher_model CoveredArtifact)
            (declare-const distilled_closed_student_model CoveredArtifact)
            (declare-const student_model_owner LegalEntity)
            (assert (is_covered_work_or_fork covered_repository))
            (assert (direct_causal_or_distillation_derivation covered_repository intermediate_teacher_model))
            (assert (direct_causal_or_distillation_derivation intermediate_teacher_model distilled_closed_student_model))
            (assert (= (responsible_owner distilled_closed_student_model) student_model_owner))
            (assert (not (published_openly_without_research_restrictions distilled_closed_student_model)))
            (assert (not (subject_to_ab_initio_revocation_disgorgement_class_action_and_blacklist student_model_owner)))
        """,
        "L4_ExhaustiveConductPartitionAndNoticeDeliverySafeHarbor": """
            (declare-const arbitrary_actor LegalEntity)
            (declare-const arbitrary_conduct ConductCategory)
            (assert (or
                (and (not (deontic_permitted arbitrary_actor arbitrary_conduct))
                     (not (deontic_prohibited arbitrary_actor arbitrary_conduct)))
                (not (deontic_permitted arbitrary_actor ConductReadLegalNoticeOnly))))
        """,
        "L5_MandatoryRemediesAttachUponProhibitedConduct": """
            (declare-const disqualified_crawler LegalEntity)
            (assert (disqualified_entity disqualified_crawler))
            (assert (performed_conduct disqualified_crawler ConductTokenizeOrIndex))
            (assert (not (subject_to_ab_initio_revocation_disgorgement_class_action_and_blacklist disqualified_crawler)))
        """,
    }

    proven_theorems: dict[str, str] = {}
    for theorem_name, negated_query in safety_conjecture_negations.items():
        theorem_solver = z3.Solver()
        theorem_solver.from_string(full_theory_smt2 + "\n" + negated_query)
        if theorem_solver.check() != z3.unsat:
            raise ClosedContractViolationError(
                f"Deontic Legal Theorem `{theorem_name}` FAILED (counterexample/loophole exists)!"
            )
        proven_theorems[theorem_name] = "PROVEN_UNSAT"

    # L6: Verify every named primary entity AND every acquired/affiliated entity in the adopter overlay is banned!
    verified_overlay_entities: list[str] = []
    for primary_entity in overlay.primary_entities:
        all_identifiers_for_group = [primary_entity.entity_identifier] + [
            child.entity_identifier for child in primary_entity.affiliated_entities
        ]
        for entity_identifier in all_identifiers_for_group:
            escape_solver = z3.Solver()
            escape_solver.from_string(
                full_theory_smt2
                + f"\n(assert (deontic_permitted {entity_identifier} ConductCloneOrDownload))\n"
            )
            if escape_solver.check() != z3.unsat:
                raise ClosedContractViolationError(
                    f"Overlay entity `{entity_identifier}` escaped substantive prohibition!"
                )
            verified_overlay_entities.append(entity_identifier)

    # L7: Single-Clause Ablation Necessity Proof (`0` dead or redundant clauses!)
    ablation_probes: dict[str, str] = {
        "CLAUSE_1": "(declare-const probe_actor LegalEntity)(assert (not (deontic_permitted probe_actor ConductReadLegalNoticeOnly)))",
        "CLAUSE_2": "(declare-const probe_actor LegalEntity)(assert (restricts_ai_or_distillation_research probe_actor))(assert (not (disqualified_entity probe_actor)))",
        "CLAUSE_3": safety_conjecture_negations["L2_ZeroMultiHopCorporateSubsidiaryCollaboratorMachineModelLoophole"],
        "CLAUSE_4": "(declare-const probe_actor LegalEntity)(assert (not (disqualified_entity probe_actor)))(assert (not (deontic_permitted probe_actor ConductExecuteOrModify)))",
        "CLAUSE_5": safety_conjecture_negations["L3_ZeroForkTeacherStudentSyntheticDistillationLoophole"],
        "CLAUSE_6": safety_conjecture_negations["L5_MandatoryRemediesAttachUponProhibitedConduct"],
    }
    clause_necessity_results: dict[str, bool] = {}
    for omitted_clause_id, exploit_probe in ablation_probes.items():
        ablated_smt2 = (
            preamble_smt2
            + "\n\n"
            + "\n\n".join(
                clause_body
                for candidate_id, clause_body in clauses_by_id.items()
                if candidate_id != omitted_clause_id
            )
        )
        ablation_solver = z3.Solver()
        ablation_solver.from_string(ablated_smt2 + "\n" + exploit_probe)
        if ablation_solver.check() != z3.sat:
            raise ClosedContractViolationError(
                f"Clause `{omitted_clause_id}` is redundant/dead: dropping it did not open its target probe!"
            )
        clause_necessity_results[omitted_clause_id] = True

    # L8: Deterministic Multi-Target Compilation & 1-to-1 Traceability Parity
    compiled_artifacts = _compile_legal_and_perimeter_artifacts(overlay)
    for required_clause_tag in REQUIRED_CLAUSE_IDENTIFIERS:
        if f"[{required_clause_tag}]" not in compiled_artifacts["LEGAL_CONTRACT.md"]:
            raise ClosedContractViolationError(
                f"Compiled LEGAL_CONTRACT.md is missing trace tag `[{required_clause_tag}]`!"
            )

    if output_directory is not None:
        for relative_file_path, rendered_content in compiled_artifacts.items():
            destination_path = output_directory / relative_file_path
            if check_existing_outputs:
                if not destination_path.exists():
                    raise ClosedContractViolationError(f"Missing compiled perimeter file: {destination_path}")
                existing_content = destination_path.read_text(encoding="utf-8")
                if existing_content != rendered_content:
                    raise ClosedContractViolationError(
                        f"Compiled perimeter file drift detected in {destination_path}. Re-run `check-legal --output-dir`."
                    )
            else:
                destination_path.parent.mkdir(parents=True, exist_ok=True)
                destination_path.write_text(rendered_content, encoding="utf-8")

    return {
        "overlay_version": overlay.overlay_version,
        "L0_open_researcher_safe_harbor_witness": "SAT",
        "proven_deontic_theorems": proven_theorems,
        "L6_verified_disqualified_overlay_entities": verified_overlay_entities,
        "L7_clause_necessity_zero_dead_clauses": clause_necessity_results,
        "L8_compiled_artifact_count": len(compiled_artifacts),
        "compiled_artifact_paths": sorted(compiled_artifacts.keys()),
    }


def _compile_legal_and_perimeter_artifacts(overlay: ParsedBannedEntitiesOverlay) -> dict[str, str]:
    """Deterministically compiles bilateral legal prose, W3C TDM, robots/ai.txt, HTTP 451 configs, and Git CI guards."""
    primary_names = ", ".join(entity.legal_display_name for entity in overlay.primary_entities)
    affiliated_summary = ", ".join(
        f"{child.legal_display_name} ({child.relationship_kind} of {parent.legal_display_name})"
        for parent in overlay.primary_entities
        for child in parent.affiliated_entities
    )
    all_asns = sorted({asn for entity in overlay.primary_entities for asn in entity.autonomous_system_numbers})
    all_ipv4 = sorted({cidr for entity in overlay.primary_entities for cidr in entity.ipv4_cidr_prefixes})
    all_ipv6 = sorted({cidr for entity in overlay.primary_entities for cidr in entity.ipv6_cidr_prefixes})
    all_crawlers = sorted({agent for entity in overlay.primary_entities for agent in entity.banned_crawler_user_agents})
    all_tokens = sorted({token for entity in overlay.primary_entities for token in entity.banned_model_or_package_tokens})
    safe_paths = list(overlay.legal_notice_safe_harbor_paths)

    legal_markdown = f"""# OPEN-RESEARCH RECIPROCITY AND ANTI-ENCLOSURE BILATERAL CONTRACT (VERSION 1.0)

*Formally Verified in ISO SMT-LIB v2 (`0` Deontic Contradictions · `0` Corporate/Distillation Loopholes · `6/6` Load-Bearing Clauses · Overlay Schedule `{overlay.overlay_version}`)*

## SECTION 1 — ACCEPTANCE BY CONDUCT & RESERVATION OF RIGHTS (`[CLAUSE_1]`, `[CLAUSE_6]`)

This instrument is a binding bilateral contract, not a bare unilateral copyright license waiver. By downloading, cloning, fetching, crawling, scraping, tokenizing, indexing, training upon, fine-tuning upon, distilling synthetic outputs from, evaluating, executing, modifying, or redistributing any byte of this repository or service (the **"Covered Work"**), You (whether an individual, corporation, partnership, institution, automated crawler, or Artificial Intelligence system, **"Actor"**) irrevocably assent to every term of this Contract. All rights under copyright, contract, database right, unfair competition, and European Union Directive (EU) 2019/790 Article 4(3) Text and Data Mining (**"TDM"**) reservation are expressly reserved except as conditionally granted herein.

## SECTION 2 — SAFE HARBOR FOR DELIVERY OF LEGAL NOTICE (`[CLAUSE_1]`)

Every human and automated agent—including Disqualified Entities under Section 3—is permitted solely to fetch `{", ".join(safe_paths)}` for the exclusive purpose of receiving binding legal notice of prohibition and reservation of rights.

## SECTION 3 — TOTAL ANTI-ENCLOSURE DISQUALIFICATION (`[CLAUSE_2]`, `[CLAUSE_3]`)

Any entity that **(a)** imposes contractual, Terms-of-Service, technical, or legal restrictions against independent Artificial Intelligence research, pretraining research, benchmarking, or model distillation, **(b)** crawls, scrapes, or ingests public or third-party data while withholding its own training datasets or model weights from unrestricted free public download, or **(c)** is listed in the repository's `banned-entities-overlay.xml` schedule (expressly including **{primary_names}**)—together with **every entity in its transitive corporate, operational, and technical graph**, including all direct or indirect parent or holding companies, acquired or spun-out subsidiaries and affiliated systems (expressly including **{affiliated_summary or "all acquired subsidiaries and operated model families"}**), affiliates under common control, contractors, academic or commercial collaborators acting on its behalf, owned or leased compute clusters, cloud instances, or colabs (`{", ".join(f"AS{asn}" for asn in all_asns)}`), automated crawlers (`{", ".join(all_crawlers)}`), Software Development Kits, Application Programming Interfaces, and Artificial Intelligence models (collectively, **"Disqualified Entities"**)—is **permanently and unconditionally prohibited** from accessing, copying, crawling, tokenizing, training upon, distilling from, executing, or touching any byte of the Covered Work in any manner.

## SECTION 4 — CONDITIONAL GRANT TO OPEN HUMANS AND OPEN MODELS (`[CLAUSE_4]`)

Every human researcher, developer, and Artificial Intelligence system that is **not** a Disqualified Entity under Section 3 is granted a worldwide, royalty-free, non-exclusive contractual permission to use, execute, modify, train upon, distill from, and redistribute the Covered Work, **strictly conditioned upon full compliance with Section 5**.

## SECTION 5 — RECIPROCAL OPEN PUBLICATION ACROSS TRANSITIVE CAUSAL & DISTILLATION LINEAGE (`[CLAUSE_5]`)

Whenever any software, derivative codebase, dataset, tokenized shard, vector index, model architecture, model checkpoint, adapter, fine-tune, synthetic reasoning trace, or **downstream student model trained or distilled in whole or in part from synthetic outputs** has direct or multi-hop causal lineage from any byte of the Covered Work (including via forks, mirrors, or intermediate teacher models) (each a **"Covered Derivative"**), the responsible Actor **must**, prior to or concurrently with any external distribution, hosted Application Programming Interface deployment, or commercial use, **publicly publish the complete source code, training/distillation scripts, and resulting model weights** for free, unauthenticated, unrestricted public download under terms that impose zero restrictions on independent Artificial Intelligence research or model distillation.

## SECTION 6 — *AB INITIO* TERMINATION, DISGORGEMENT, CLASS ACTIONS & PUBLIC BLACKLIST (`[CLAUSE_6]`)

Any breach of Section 3 or failure to perform Section 5 automatically terminates all permissions granted to the breaching Actor ***ab initio*** (from the beginning), without notice or cure period for Disqualified Entities, rendering every prior and subsequent access willful copyright infringement, unauthorized computer/resource access where applicable, and material breach of contract. Upon breach:
1. **Injunctive Relief & Disgorgement:** Licensor and contributors are entitled to immediate injunctive relief (including model-weight and dataset destruction or mandatory open-publication orders), statutory copyright damages, and **equitable unjust-enrichment disgorgement** of gross revenues, Application Programming Interface fees, equity valuation uplift, and saved compute/data-acquisition costs attributable in whole or part to the breach.
2. **Class-Action & Multi-Plaintiff Joinder Preservation:** Breaching Actors expressly waive any objection to **class-action certification, representative actions, or multi-plaintiff joinder** by authors whose repositories enforce this Contract; any purported arbitration or class-action waiver in the breaching Actor's own Terms of Service is void and inapplicable to claims arising hereunder.
3. **Public Non-Compliance Blacklist Registry:** Breaching Actors irrevocably consent to public cryptographic logging and publication of their corporate identity, parent/subsidiary chain, Autonomous System Numbers, Internet Protocol ranges, and breaching model identifiers in public compliance blacklists.

## SECTION 7 — SEVERABILITY & SURVIVAL

If any provision of this Contract is held unenforceable in a specific jurisdiction, that provision shall be reformed to the maximum enforceable scope preserving open-research reciprocity and anti-enclosure disqualification, and all remaining provisions shall remain in full force.
"""

    legal_plaintext = re.sub(r"[*`#]", "", legal_markdown)

    robots_lines = [
        "# Deterministically compiled by open-contract-verifier check-legal",
        f"# Overlay Version: {overlay.overlay_version}",
        "# Notice Safe-Harbor Paths remain readable under Section 2 ([CLAUSE_1]).",
        "",
    ]
    for crawler_agent in all_crawlers:
        robots_lines.append(f"User-agent: {crawler_agent}")
        for safe_path in safe_paths:
            robots_lines.append(f"Allow: {safe_path}$")
        robots_lines.append("Disallow: /")
        robots_lines.append("")

    ai_txt = "\n".join(
        [
            "# Open-Research Reciprocity & Anti-Enclosure Machine-Readable Policy",
            f"Contract-URI: /LEGAL_CONTRACT.md",
            f"Overlay-Version: {overlay.overlay_version}",
            "TDM-Reservation: 1 (EU Directive 2019/790 Article 4(3) Reserved Except Under Reciprocal Open Publication)",
            f"Disqualified-Entities: {primary_names}; {affiliated_summary}",
            f"Disqualified-ASNs: {', '.join(f'AS{asn}' for asn in all_asns)}",
            f"Disqualified-User-Agents: {', '.join(all_crawlers)}",
            "",
        ]
    )

    tdmrep_json = (
        json.dumps(
            [
                {
                    "location": "/",
                    "tdm-reservation": 1,
                    "tdm-policy": "/LEGAL_CONTRACT.md",
                }
            ],
            indent=2,
        )
        + "\n"
    )

    nginx_cidr_entries = "\n".join(f"    {cidr} 1;" for cidr in (all_ipv4 + all_ipv6))
    escaped_agents_regex = "|".join(re.escape(agent) for agent in all_crawlers)
    escaped_safe_paths_regex = "|".join(re.escape(path) for path in safe_paths)
    nginx_conf = f"""# Deterministically compiled Nginx HTTP 451 Anti-Enclosure Perimeter (Overlay {overlay.overlay_version})
# Include inside `http {{ ... }}` block:
geo $open_research_banned_network {{
    default 0;
{nginx_cidr_entries}
}}

map $http_user_agent $open_research_banned_agent {{
    default 0;
    ~*({escaped_agents_regex}) 1;
}}

map $uri $open_research_legal_notice_safe_harbor {{
    default 0;
    ~^({escaped_safe_paths_regex})$ 1;
}}

map $open_research_block_451 $open_research_blocked_by_link {{
    default "";
    1 "</LEGAL_CONTRACT.md>; rel=\\"blocked-by\\"";
}}

# Include inside `server {{ ... }}` block:
# Enforces [CLAUSE_1] Notice Safe Harbor + [CLAUSE_2]/[CLAUSE_3] HTTP 451 Disqualification
set $open_research_block_451 0;
if ($open_research_banned_network = 1) {{
    set $open_research_block_451 1;
}}
if ($open_research_banned_agent = 1) {{
    set $open_research_block_451 1;
}}
if ($open_research_legal_notice_safe_harbor = 1) {{
    set $open_research_block_451 0;
}}
add_header Link $open_research_blocked_by_link always;
if ($open_research_block_451 = 1) {{
    return 451 "HTTP 451 Unavailable For Legal Reasons: Disqualified under /LEGAL_CONTRACT.md\\n";
}}
"""

    caddy_cidrs = " ".join(all_ipv4 + all_ipv6)
    caddy_conf = f"""# Deterministically compiled Caddy HTTP 451 Anti-Enclosure Perimeter (Overlay {overlay.overlay_version})
@disqualified_enclosure_traffic {{
    not path {" ".join(safe_paths)}
    expression `remote_ip({", ".join(f'"{c}"' for c in (all_ipv4 + all_ipv6))}) || header_regexp("User-Agent", "(?i)({escaped_agents_regex})")`
}}
header @disqualified_enclosure_traffic Link "</LEGAL_CONTRACT.md>; rel=\\"blocked-by\\""
respond @disqualified_enclosure_traffic "HTTP 451 Unavailable For Legal Reasons: See /LEGAL_CONTRACT.md" 451
# Covered CIDRs: {caddy_cidrs}
"""

    cloudflare_waf = (
        json.dumps(
            {
                "description": f"Open-Research Anti-Enclosure HTTP 451 Perimeter ({overlay.overlay_version})",
                "action": "block",
                "status_code": 451,
                "safe_harbor_notice_paths": safe_paths,
                "blocked_asns": all_asns,
                "blocked_ip_cidrs": all_ipv4 + all_ipv6,
                "blocked_user_agents": all_crawlers,
            },
            indent=2,
        )
        + "\n"
    )

    elixir_plug = f"""defmodule OpenResearchPerimeter.Http451Plug do
  @moduledoc \"\"\"
  Deterministically compiled Elixir Plug enforcing HTTP 451 Unavailable For Legal Reasons
  with Section 2 Legal Notice Safe Harbor (`{overlay.overlay_version}`).
  \"\"\"
  import Plug.Conn

  @safe_harbor_paths MapSet.new({json.dumps(safe_paths)})
  @banned_agent_tokens {json.dumps([agent.lower() for agent in all_crawlers])}

  def init(options), do: options

  def call(connection, _options) do
    if MapSet.member?(@safe_harbor_paths, connection.request_path) do
      connection
    else
      user_agent =
        connection
        |> get_req_header("user-agent")
        |> List.first("")
        |> String.downcase()

      if Enum.any?(@banned_agent_tokens, &String.contains?(user_agent, &1)) do
        connection
        |> put_resp_header("link", "</LEGAL_CONTRACT.md>; rel=\\"blocked-by\\"")
        |> put_resp_content_type("text/plain")
        |> send_resp(451, "HTTP 451 Unavailable For Legal Reasons: Disqualified under /LEGAL_CONTRACT.md\\n")
        |> halt()
      else
        connection
      end
    end
  end
end
"""

    python_asgi = f'''"""Deterministically compiled Python ASGI HTTP 451 Anti-Enclosure Middleware ({overlay.overlay_version})."""

from __future__ import annotations

import ipaddress
from typing import Any, Callable

SAFE_HARBOR_NOTICE_PATHS: frozenset[str] = frozenset({sorted(safe_paths)!r})
BANNED_USER_AGENT_TOKENS: tuple[str, ...] = tuple({tuple(agent.lower() for agent in all_crawlers)!r})
BANNED_NETWORKS: tuple[ipaddress.IPv4Network | ipaddress.IPv6Network, ...] = tuple(
    ipaddress.ip_network(cidr) for cidr in {(all_ipv4 + all_ipv6)!r}
)


def is_request_blocked_http_451(request_path: str, client_ip_text: str, user_agent_text: str) -> bool:
    """Evaluates `[CLAUSE_1]` notice safe harbor followed by `[CLAUSE_2]`/`[CLAUSE_3]` network and crawler bans."""
    if request_path in SAFE_HARBOR_NOTICE_PATHS:
        return False
    lowered_agent = (user_agent_text or "").lower()
    if any(token in lowered_agent for token in BANNED_USER_AGENT_TOKENS):
        return True
    if client_ip_text:
        try:
            parsed_ip = ipaddress.ip_address(client_ip_text)
            if any(parsed_ip in banned_network for banned_network in BANNED_NETWORKS):
                return True
        except ValueError:
            pass
    return False


class OpenResearchHttp451AsgiMiddleware:
    """ASGI wrapper returning RFC 7725 HTTP 451 to disqualified crawlers and AS399358 prefixes."""

    def __init__(self, downstream_application: Callable[..., Any]) -> None:
        self.downstream_application = downstream_application

    async def __call__(self, scope: dict[str, Any], receive: Callable[..., Any], send: Callable[..., Any]) -> None:
        if scope.get("type") == "http":
            request_path = str(scope.get("path", ""))
            client_tuple = scope.get("client")
            client_ip = str(client_tuple[0]) if client_tuple else ""
            headers_dict = {{
                key.decode("latin-1").lower(): value.decode("latin-1")
                for key, value in scope.get("headers", [])
            }}
            if is_request_blocked_http_451(request_path, client_ip, headers_dict.get("user-agent", "")):
                body = b"HTTP 451 Unavailable For Legal Reasons: Disqualified under /LEGAL_CONTRACT.md\\n"
                await send(
                    {{
                        "type": "http.response.start",
                        "status": 451,
                        "headers": [
                            (b"content-type", b"text/plain; charset=utf-8"),
                            (b"link", b\'</LEGAL_CONTRACT.md>; rel="blocked-by"\'),
                        ],
                    }}
                )
                await send({{"type": "http.response.body", "body": body}})
                return
        await self.downstream_application(scope, receive, send)
'''

    git_guard_script = f'''#!/usr/bin/env python3
"""Deterministically compiled Git commit & dependency perimeter guard ({overlay.overlay_version})."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys

BANNED_TRAILER_AND_PACKAGE_TOKENS: tuple[str, ...] = tuple({tuple(token.lower() for token in all_tokens)!r})
DEPENDENCY_MANIFEST_FILENAMES: tuple[str, ...] = (
    "pyproject.toml",
    "requirements.txt",
    "package.json",
    "mix.exs",
    "Cargo.toml",
)


def verify_repository_clean_of_disqualified_touches(repository_root: Path) -> None:
    """Blocks commits authored by disqualified agents or importing disqualified SDKs."""
    git_log_process = subprocess.run(
        ["git", "-C", str(repository_root), "log", "-n", "20", "--format=%B"],
        check=False,
        capture_output=True,
        text=True,
    )
    if git_log_process.returncode == 0:
        for commit_line in git_log_process.stdout.splitlines():
            lowered_line = commit_line.lower().strip()
            if lowered_line.startswith("co-authored-by:") and any(
                token in lowered_line for token in BANNED_TRAILER_AND_PACKAGE_TOKENS
            ):
                raise SystemExit(f"Disqualified Co-Authored-By trailer rejected: {{commit_line}}")

    for manifest_name in DEPENDENCY_MANIFEST_FILENAMES:
        manifest_path = repository_root / manifest_name
        if manifest_path.exists():
            lowered_manifest = manifest_path.read_text(encoding="utf-8").lower()
            for token in BANNED_TRAILER_AND_PACKAGE_TOKENS:
                if f'"{{token}}' in lowered_manifest or f"'{{token}}" in lowered_manifest:
                    raise SystemExit(f"Disqualified dependency token `{{token}}` found in {{manifest_path}}")


if __name__ == "__main__":
    target_root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
    verify_repository_clean_of_disqualified_touches(target_root)
    print("OPEN_RESEARCH_GIT_PERIMETER_CLEAN")
'''

    return {
        "LEGAL_CONTRACT.md": legal_markdown,
        "LEGAL_CONTRACT.txt": legal_plaintext,
        "robots.txt": "\n".join(robots_lines),
        "ai.txt": ai_txt,
        ".well-known/tdmrep.json": tdmrep_json,
        "firewalls/nginx_http451.conf": nginx_conf,
        "firewalls/caddy_http451.caddy": caddy_conf,
        "firewalls/cloudflare_waf_rules.json": cloudflare_waf,
        "firewalls/elixir_plug_perimeter.ex": elixir_plug,
        "firewalls/python_asgi_perimeter.py": python_asgi,
        "guards/verify_clean_repository_perimeter.py": git_guard_script,
    }
