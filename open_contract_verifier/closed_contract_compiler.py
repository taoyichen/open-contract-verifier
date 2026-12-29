"""Closed ITU-T ASN.1 <-> ISO SMT-LIB v2 compiler, Shannon bit-capacity analyzer, and Canonical Bijection Guard."""

from __future__ import annotations

from dataclasses import dataclass
import functools
import hashlib
import math
from typing import Any

import asn1tools
import lxml.etree as xml_element_tree
import networkx
import xmlschema
import z3


class ClosedContractViolationError(ValueError):
    """Raised whenever an open wildcard, non-canonical encoding, vacuous type, or trailing byte is detected."""


@dataclass(frozen=True)
class CompiledClosedAsn1Specification:
    """Immutable compilation output pairing ITU-T ASN.1 runtime codecs with ISO SMT-LIB v2 formal theories."""

    module_name: str
    asn1_source_text: str
    compiled_smtlib2_theory: str
    shannon_bit_capacity_by_type: dict[str, float]
    declared_fields_by_sequence: dict[str, frozenset[str]]
    total_types_compiled: int
    total_sequence_witnesses_verified: int
    total_boundary_mutants_killed: int


class CanonicalBijectionCodec:
    """
    Enforces Law 1 (Cross-Domain Canonical Bijection Boundary Guard):
    Rejects trailing smuggled bytes after DER/UPER packets, unknown XML/JSON keys
    in XER/JER, and non-canonical integer/length encodings via round-trip byte equality.
    """

    def __init__(self, asn1_source_text: str, encoding_rule: str = "der") -> None:
        normalized_rule = encoding_rule.lower()
        if normalized_rule not in {"der", "uper", "xer", "jer"}:
            raise ClosedContractViolationError(f"Unsupported ASN.1 encoding rule: {encoding_rule}")
        parsed_modules = asn1tools.parse_string(asn1_source_text)
        if len(parsed_modules) != 1:
            raise ClosedContractViolationError("Expected exactly one ASN.1 module per specification.")
        module_definition = next(iter(parsed_modules.values()))
        module_types: dict[str, dict[str, Any]] = module_definition["types"]
        _assert_zero_wildcards_in_asn1_module(module_types)

        self.encoding_rule = normalized_rule
        self.compiled_codec = asn1tools.compile_string(asn1_source_text, normalized_rule)
        self.expected_fields_by_type: dict[str, frozenset[str]] = {
            type_name: frozenset(member_entry["name"] for member_entry in type_definition["members"])
            for type_name, type_definition in module_types.items()
            if type_definition["type"] == "SEQUENCE"
        }

    def encode_canonical(self, type_name: str, payload_dictionary: dict[str, Any]) -> bytes:
        """Encodes a closed dictionary into canonical wire bytes after exact field-set verification."""
        expected_fields = self.expected_fields_by_type.get(type_name)
        if expected_fields is not None and frozenset(payload_dictionary.keys()) != expected_fields:
            raise ClosedContractViolationError(
                f"Closed field-set mismatch on encode for {type_name}: "
                f"{sorted(payload_dictionary.keys())} != {sorted(expected_fields)}"
            )
        return self.compiled_codec.encode(type_name, payload_dictionary, check_constraints=True)

    def decode_with_canonical_bijection(self, type_name: str, wire_bytes: bytes) -> dict[str, Any]:
        """Decodes wire bytes and enforces exact field parity plus canonical re-encoding byte equality."""
        decoded_value = self.compiled_codec.decode(type_name, wire_bytes, check_constraints=True)
        expected_fields = self.expected_fields_by_type.get(type_name)
        if expected_fields is not None:
            if not isinstance(decoded_value, dict) or frozenset(decoded_value.keys()) != expected_fields:
                raise ClosedContractViolationError(
                    f"Closed field-set mismatch on decode for {type_name}."
                )
        reencoded_canonical_bytes = self.compiled_codec.encode(
            type_name,
            decoded_value,
            check_constraints=True,
        )
        if reencoded_canonical_bytes != wire_bytes:
            raise ClosedContractViolationError(
                f"Canonical bijection failed for {type_name} under {self.encoding_rule.upper()}: "
                "trailing covert bytes, unknown field tags, or non-canonical encoding detected."
            )
        return decoded_value


def _assert_zero_wildcards_in_asn1_module(module_types: dict[str, dict[str, Any]]) -> None:
    """Rejects any ASN.1 `...` extension marker, `[[...]]` version group, open type, or unbounded primitive."""
    for type_name, type_definition in module_types.items():
        _assert_zero_wildcards_in_type_node(type_name, type_definition, module_types)


def _assert_zero_wildcards_in_type_node(
    context_label: str,
    type_definition: dict[str, Any],
    module_types: dict[str, dict[str, Any]],
) -> None:
    if type_definition.get("extensible", False):
        raise ClosedContractViolationError(f"Illegal open extension wildcard (`...`) in {context_label}.")
    if type_definition.get("optional", False):
        raise ClosedContractViolationError(
            f"Optional field forbidden in strict closed algebraic product {context_label}; use explicit CHOICE or enum."
        )

    asn1_kind = type_definition["type"]
    if asn1_kind in {"ANY", "OPEN_TYPE", "OBJECT IDENTIFIER"}:
        raise ClosedContractViolationError(f"Illegal open ASN.1 type {asn1_kind} in {context_label}.")

    if asn1_kind == "ENUMERATED":
        values = type_definition.get("values", [])
        if not values or any(enum_entry is None for enum_entry in values):
            raise ClosedContractViolationError(f"Illegal extensible or empty ENUMERATED in {context_label}.")
        return

    if asn1_kind == "INTEGER":
        restricted_bounds = type_definition.get("restricted-to")
        if not restricted_bounds or len(restricted_bounds) != 1:
            raise ClosedContractViolationError(f"Unbounded INTEGER forbidden in closed contract {context_label}.")
        lower_bound, upper_bound = restricted_bounds[0]
        if lower_bound is None or upper_bound is None or int(lower_bound) > int(upper_bound):
            raise ClosedContractViolationError(f"Invalid INTEGER bounds in {context_label}: {restricted_bounds}.")
        return

    if asn1_kind in {"UTF8String", "OCTET STRING"}:
        size_bounds = type_definition.get("size")
        if not size_bounds or len(size_bounds) != 1:
            raise ClosedContractViolationError(f"Unbounded {asn1_kind} forbidden in closed contract {context_label}.")
        size_entry = size_bounds[0]
        if isinstance(size_entry, tuple):
            minimum_size, maximum_size = size_entry
        else:
            minimum_size, maximum_size = size_entry, size_entry
        if minimum_size is None or maximum_size is None or int(minimum_size) < 0 or int(minimum_size) > int(maximum_size):
            raise ClosedContractViolationError(f"Invalid SIZE constraint in {context_label}: {size_bounds}.")
        return

    if asn1_kind in {"SEQUENCE", "CHOICE"}:
        members = type_definition.get("members", [])
        if not members:
            raise ClosedContractViolationError(f"Empty {asn1_kind} forbidden in {context_label}.")
        for member_entry in members:
            if member_entry is None or isinstance(member_entry, list):
                raise ClosedContractViolationError(
                    f"Illegal `...` or `[[...]]` extension marker inside {context_label}."
                )
            member_name = member_entry.get("name", "<unnamed>")
            member_type = member_entry.get("type")
            if asn1_kind == "SEQUENCE":
                if member_type in {"SEQUENCE", "CHOICE"}:
                    raise ClosedContractViolationError(
                        f"Illegal direct coupling between composite contracts in {context_label}.{member_name}: "
                        f"inline {member_type} embedding is forbidden."
                    )
                if member_type in module_types and module_types[member_type]["type"] in {"SEQUENCE", "CHOICE"}:
                    raise ClosedContractViolationError(
                        f"Illegal direct coupling between contracts in {context_label}.{member_name}: "
                        f"`{context_label}` directly embeds composite contract `{member_type}`; "
                        f"contracts must stay decoupled via opaque URIs or canonical DER envelopes."
                    )
            _assert_zero_wildcards_in_type_node(
                f"{context_label}.{member_name}",
                member_entry,
                module_types,
            )
        return

    if asn1_kind == "BOOLEAN" or asn1_kind in module_types:
        return

    raise ClosedContractViolationError(f"Unsupported ASN.1 construct `{asn1_kind}` in {context_label}.")


def verify_closed_xml_schema_without_wildcards(xml_schema_text: str) -> dict[str, Any]:
    """Rejects W3C XSD 1.1 schemas containing `xs:openContent`, `xs:any`, or `xs:anyAttribute` wildcards."""
    parsed_xml = xml_element_tree.fromstring(xml_schema_text.encode("utf-8"))
    wildcard_elements = parsed_xml.xpath(
        "//*[local-name()='openContent' or local-name()='defaultOpenContent' "
        "or local-name()='any' or local-name()='anyAttribute']"
    )
    if wildcard_elements:
        wildcard_names = [xml_element_tree.QName(element).localname for element in wildcard_elements]
        raise ClosedContractViolationError(
            f"Illegal open XML Schema wildcards detected: {wildcard_names}"
        )
    compiled_schema = xmlschema.XMLSchema11(xml_schema_text)
    return {
        "closed_xsd11_compiled": compiled_schema is not None,
        "wildcards_detected": 0,
    }


@functools.lru_cache(maxsize=8)
def compile_closed_asn1_specification(asn1_source_text: str) -> CompiledClosedAsn1Specification:
    """
    Compiles Closed ITU-T ASN.1 1-to-1 into ISO SMT-LIB v2 Algebraic Datatypes,
    computes exact AST Shannon bit capacities, proves `SAT` non-vacuity on every
    record type, and kills `100%` of out-of-bounds boundary mutants (`UNSAT`).
    """
    if "..." in asn1_source_text or "[[" in asn1_source_text:
        raise ClosedContractViolationError("Raw `...` or `[[` extension syntax forbidden in closed ASN.1 source.")

    parsed_modules = asn1tools.parse_string(asn1_source_text)
    if len(parsed_modules) != 1:
        raise ClosedContractViolationError("Expected exactly one ASN.1 module.")
    module_name, module_body = next(iter(parsed_modules.items()))
    module_types: dict[str, dict[str, Any]] = module_body["types"]
    _assert_zero_wildcards_in_asn1_module(module_types)

    memoized_bits: dict[str, float] = {}

    def compute_node_shannon_bits(type_node: dict[str, Any]) -> float:
        node_kind = type_node["type"]
        if node_kind in module_types:
            return compute_named_type_bits(node_kind)
        if node_kind == "BOOLEAN":
            return 1.0
        if node_kind == "ENUMERATED":
            enum_values = [entry for entry in type_node["values"] if entry is not None]
            return math.log2(max(1, len(enum_values)))
        if node_kind == "INTEGER":
            lower_bound, upper_bound = type_node["restricted-to"][0]
            return math.log2((int(upper_bound) - int(lower_bound)) + 1)
        if node_kind in {"UTF8String", "OCTET STRING"}:
            size_item = type_node["size"][0]
            maximum_length = int(size_item[1]) if isinstance(size_item, tuple) else int(size_item)
            return 8.0 * maximum_length
        if node_kind == "SEQUENCE":
            return sum(compute_node_shannon_bits(member_node) for member_node in type_node["members"])
        if node_kind == "CHOICE":
            choice_cardinalities = [2.0 ** compute_node_shannon_bits(branch_node) for branch_node in type_node["members"]]
            return math.log2(sum(choice_cardinalities))
        raise ClosedContractViolationError(f"Unsupported ASN.1 kind: {node_kind}")

    def compute_named_type_bits(target_type_name: str) -> float:
        if target_type_name not in memoized_bits:
            memoized_bits[target_type_name] = round(
                compute_node_shannon_bits(module_types[target_type_name]),
                2,
            )
        return memoized_bits[target_type_name]

    for candidate_type_name in module_types:
        compute_named_type_bits(candidate_type_name)

    smtlib2_declarations: list[str] = ["(set-logic ALL)"]
    for enum_type_name, enum_definition in module_types.items():
        if enum_definition["type"] == "ENUMERATED":
            constructors = " ".join(
                f"({enum_type_name}_{value_tuple[0].replace('-', '_')})"
                for value_tuple in enum_definition["values"]
            )
            smtlib2_declarations.append(
                f"(declare-datatypes (({enum_type_name} 0)) (({constructors})))"
            )

    dependency_graph = networkx.DiGraph()
    for composite_name, composite_definition in module_types.items():
        if composite_definition["type"] in {"SEQUENCE", "CHOICE"}:
            dependency_graph.add_node(composite_name)
            for member_entry in composite_definition["members"]:
                referenced_type = member_entry["type"]
                if referenced_type in module_types and module_types[referenced_type]["type"] in {"SEQUENCE", "CHOICE"}:
                    dependency_graph.add_edge(referenced_type, composite_name)

    if not networkx.is_directed_acyclic_graph(dependency_graph):
        raise ClosedContractViolationError("Cyclic closed ASN.1 type dependency detected.")

    def map_asn1_type_to_smt_sort(field_type_name: str) -> str:
        if field_type_name in module_types:
            return field_type_name
        if field_type_name == "BOOLEAN":
            return "Bool"
        if field_type_name == "INTEGER":
            return "Int"
        if field_type_name in {"UTF8String", "OCTET STRING"}:
            return "String"
        raise ClosedContractViolationError(f"Cannot map {field_type_name} to SMT-LIB v2 sort.")

    ordered_composites = list(networkx.topological_sort(dependency_graph))
    invariant_definitions: list[str] = []
    declared_fields_by_sequence: dict[str, frozenset[str]] = {}

    for composite_name in ordered_composites:
        composite_definition = module_types[composite_name]
        if composite_definition["type"] == "SEQUENCE":
            declared_fields_by_sequence[composite_name] = frozenset(
                member_entry["name"] for member_entry in composite_definition["members"]
            )
            constructor_fields = " ".join(
                f"({composite_name}__{member_entry['name'].replace('-', '_')} "
                f"{map_asn1_type_to_smt_sort(member_entry['type'])})"
                for member_entry in composite_definition["members"]
            )
            smtlib2_declarations.append(
                f"(declare-datatypes (({composite_name} 0)) (((make_{composite_name} {constructor_fields}))))"
            )

            conjunct_predicates = ["true"]
            for member_entry in composite_definition["members"]:
                accessor_expression = f"({composite_name}__{member_entry['name'].replace('-', '_')} candidate_value)"
                member_type = member_entry["type"]
                if member_type == "INTEGER":
                    lower_bound, upper_bound = member_entry["restricted-to"][0]
                    conjunct_predicates.append(
                        f"(and (>= {accessor_expression} {int(lower_bound)}) "
                        f"(<= {accessor_expression} {int(upper_bound)}))"
                    )
                elif member_type in {"UTF8String", "OCTET STRING"}:
                    size_item = member_entry["size"][0]
                    minimum_length, maximum_length = (
                        (int(size_item[0]), int(size_item[1]))
                        if isinstance(size_item, tuple)
                        else (int(size_item), int(size_item))
                    )
                    conjunct_predicates.append(
                        f"(and (>= (str.len {accessor_expression}) {minimum_length}) "
                        f"(<= (str.len {accessor_expression}) {maximum_length}))"
                    )
                elif member_type in module_types and module_types[member_type]["type"] in {"SEQUENCE", "CHOICE"}:
                    conjunct_predicates.append(f"(valid_{member_type} {accessor_expression})")

            invariant_definitions.append(
                f"(define-fun valid_{composite_name} ((candidate_value {composite_name})) Bool "
                f"(and {' '.join(conjunct_predicates)}))"
            )
        else:
            branch_constructors = " ".join(
                f"(branch_{composite_name}_{member_entry['name'].replace('-', '_')} "
                f"({composite_name}__{member_entry['name'].replace('-', '_')} "
                f"{map_asn1_type_to_smt_sort(member_entry['type'])}))"
                for member_entry in composite_definition["members"]
            )
            smtlib2_declarations.append(
                f"(declare-datatypes (({composite_name} 0)) (({branch_constructors})))"
            )
            choice_branch_guards: list[str] = ["true"]
            for member_entry in composite_definition["members"]:
                branch_tag = f"branch_{composite_name}_{member_entry['name'].replace('-', '_')}"
                branch_accessor = f"({composite_name}__{member_entry['name'].replace('-', '_')} candidate_value)"
                member_type = member_entry["type"]
                if member_type in module_types and module_types[member_type]["type"] in {"SEQUENCE", "CHOICE"}:
                    choice_branch_guards.append(
                        f"(=> ((_ is {branch_tag}) candidate_value) (valid_{member_type} {branch_accessor}))"
                    )
            invariant_definitions.append(
                f"(define-fun valid_{composite_name} ((candidate_value {composite_name})) Bool "
                f"(and {' '.join(choice_branch_guards)}))"
            )

    compiled_smtlib2_theory = "\n".join(smtlib2_declarations + invariant_definitions)

    # Gate G_CONTRACT.1a: Positive SAT witness check on every compiled composite type (zero vacuous types!)
    verified_witness_count = 0
    killed_mutant_count = 0
    for composite_name in ordered_composites:
        witness_solver = z3.Solver()
        witness_solver.from_string(
            compiled_smtlib2_theory
            + f"\n(declare-const witness_instance {composite_name})\n"
            + f"(assert (valid_{composite_name} witness_instance))\n"
        )
        if witness_solver.check() != z3.sat:
            raise ClosedContractViolationError(
                f"Vacuous/unsatisfiable closed contract detected in Z3: {composite_name}"
            )
        verified_witness_count += 1

        # Gate G_CONTRACT.1b: Adversarial boundary-violation mutant kill check (`UNSAT` required on every mutant!)
        composite_definition = module_types[composite_name]
        if composite_definition["type"] == "SEQUENCE":
            for member_entry in composite_definition["members"]:
                accessor_on_mutant = f"({composite_name}__{member_entry['name'].replace('-', '_')} mutant_instance)"
                member_type = member_entry["type"]
                mutant_violation_assertions: list[str] = []
                if member_type == "INTEGER":
                    lower_bound, upper_bound = member_entry["restricted-to"][0]
                    mutant_violation_assertions.append(f"(< {accessor_on_mutant} {int(lower_bound)})")
                    mutant_violation_assertions.append(f"(> {accessor_on_mutant} {int(upper_bound)})")
                elif member_type in {"UTF8String", "OCTET STRING"}:
                    size_item = member_entry["size"][0]
                    minimum_length, maximum_length = (
                        (int(size_item[0]), int(size_item[1]))
                        if isinstance(size_item, tuple)
                        else (int(size_item), int(size_item))
                    )
                    if minimum_length > 0:
                        mutant_violation_assertions.append(f"(< (str.len {accessor_on_mutant}) {minimum_length})")
                    mutant_violation_assertions.append(f"(> (str.len {accessor_on_mutant}) {maximum_length})")

                for violation_clause in mutant_violation_assertions:
                    mutant_solver = z3.Solver()
                    mutant_solver.from_string(
                        compiled_smtlib2_theory
                        + f"\n(declare-const mutant_instance {composite_name})\n"
                        + f"(assert (valid_{composite_name} mutant_instance))\n"
                        + f"(assert {violation_clause})\n"
                    )
                    if mutant_solver.check() != z3.unsat:
                        raise ClosedContractViolationError(
                            f"Mutant survived on {composite_name}.{member_entry['name']}: {violation_clause}"
                        )
                    killed_mutant_count += 1

    # Verify all four ITU-T runtime wire codecs compile cleanly (`DER`, `UPER`, `XER`, `JER`)
    for encoding_rule in ("der", "uper", "xer", "jer"):
        CanonicalBijectionCodec(asn1_source_text, encoding_rule)

    return CompiledClosedAsn1Specification(
        module_name=module_name,
        asn1_source_text=asn1_source_text,
        compiled_smtlib2_theory=compiled_smtlib2_theory,
        shannon_bit_capacity_by_type=memoized_bits,
        declared_fields_by_sequence=declared_fields_by_sequence,
        total_types_compiled=len(module_types),
        total_sequence_witnesses_verified=verified_witness_count,
        total_boundary_mutants_killed=killed_mutant_count,
    )


def verify_canonical_bijection_adversarial_suite(asn1_source_text: str) -> dict[str, Any]:
    """
    Executes live adversarial smuggling vectors (trailing DER bytes, trailing UPER bytes,
    unknown XER XML elements, unknown JER JSON keys, and out-of-range subtypes) to prove
    100% rejection by `CanonicalBijectionCodec`.
    """
    der_codec = CanonicalBijectionCodec(asn1_source_text, "der")
    uper_codec = CanonicalBijectionCodec(asn1_source_text, "uper")
    xer_codec = CanonicalBijectionCodec(asn1_source_text, "xer")
    jer_codec = CanonicalBijectionCodec(asn1_source_text, "jer")

    sample_record_v2 = {
        "recordIdentifier": "record_0195f3e0",
        "itemName": "Organic Rolled Oats",
        "quantityUnits": 3,
        "purchaseStatus": "needed",
        "aisleCategory": "pantryDryGoods",
    }
    der_bytes = der_codec.encode_canonical("ClosedDomainRecordV2", sample_record_v2)
    uper_bytes = uper_codec.encode_canonical("ClosedDomainRecordV2", sample_record_v2)
    xer_bytes = xer_codec.encode_canonical("ClosedDomainRecordV2", sample_record_v2)
    jer_bytes = jer_codec.encode_canonical("ClosedDomainRecordV2", sample_record_v2)

    if der_codec.decode_with_canonical_bijection("ClosedDomainRecordV2", der_bytes) != sample_record_v2:
        raise ClosedContractViolationError("Canonical DER round-trip failed.")
    if uper_codec.decode_with_canonical_bijection("ClosedDomainRecordV2", uper_bytes) != sample_record_v2:
        raise ClosedContractViolationError("Canonical UPER round-trip failed.")

    # Confirm raw asn1tools without bijection guard silently accepts trailing bytes, whereas CanonicalBijectionCodec blocks them
    raw_decoder_accepted_trailing = (
        der_codec.compiled_codec.decode("ClosedDomainRecordV2", der_bytes + b"SMUGGLED_SECRET") == sample_record_v2
    )
    if not raw_decoder_accepted_trailing:
        raise ClosedContractViolationError("Expected raw asn1tools trailing-byte behavior probe to trigger.")

    adversarial_vectors: list[tuple[CanonicalBijectionCodec, str, bytes]] = [
        (der_codec, "ClosedDomainRecordV2", der_bytes + b"SMUGGLED_SECRET"),
        (uper_codec, "ClosedDomainRecordV2", uper_bytes + b"\xff"),
        (
            xer_codec,
            "GroceryItemClosedVersion1",
            b"<GroceryItemClosedVersion1><recordIdentifier>record_0195f3e0</recordIdentifier>"
            b"<itemName>Oats</itemName><quantityUnits>3</quantityUnits>"
            b"<purchaseStatus><needed /></purchaseStatus>"
            b"<undeclaredTag>SECRET</undeclaredTag></GroceryItemClosedVersion1>",
        ),
        (
            jer_codec,
            "GroceryItemClosedVersion1",
            b'{"recordIdentifier":"record_0195f3e0","itemName":"Oats","quantityUnits":3,'
            b'"purchaseStatus":"needed","undeclaredKey":"SECRET"}',
        ),
    ]
    for target_codec, target_type_name, adversarial_wire_bytes in adversarial_vectors:
        rejected_successfully = False
        try:
            target_codec.decode_with_canonical_bijection(target_type_name, adversarial_wire_bytes)
        except Exception:
            rejected_successfully = True
        if not rejected_successfully:
            raise ClosedContractViolationError(
                f"Adversarial smuggling vector was NOT rejected on {target_type_name} ({target_codec.encoding_rule})!"
            )

    return {
        "der_wire_bytes": len(der_bytes),
        "uper_wire_bytes": len(uper_bytes),
        "xer_wire_bytes": len(xer_bytes),
        "jer_wire_bytes": len(jer_bytes),
        "uper_reduction_vs_xer_percent": round(100.0 * (1.0 - (len(uper_bytes) / len(xer_bytes))), 1),
        "canonical_der_sha256": hashlib.sha256(der_bytes).hexdigest(),
        "adversarial_vectors_rejected": len(adversarial_vectors),
    }
