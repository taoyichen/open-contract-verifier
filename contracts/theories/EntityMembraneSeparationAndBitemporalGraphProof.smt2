(set-logic ALL)

;; ============================================================================
;; Milner Bigraph Recursive Entities, Cell-Membrane Separation, Yoneda External
;; Equivalence & SQL:2011 Bitemporal UTC Graph Evolution Proof
;; ============================================================================

(declare-datatypes (
  (EntityMembraneBox 0)
  (MembraneRelationshipEdge 0)
  (EntityTemporalSlice 0)
  (ExternalYonedaObservation 0)
) (
  ((make_entity_box
    (entity_id Int)
    (has_parent Bool)
    (parent_entity_id Int)
    (containment_depth Int)
    (exposed_port_signature Int)
    (private_interior_state Int)))
  ((make_membrane_relationship
    (rel_id Int)
    (has_parent_rel Bool)
    (parent_rel_id Int)
    (rel_depth Int)
    (subject_entity_id Int)
    (object_entity_id Int)
    (effective_start_utc Int)
    (effective_end_utc Int)
    (last_synced_utc Int)
    (is_active Bool)))
  ((make_temporal_slice
    (slice_owner_id Int)
    (valid_from_utc Int)
    (valid_until_utc Int)
    (recorded_at_utc Int)
    (slice_payload_digest Int)))
  ((make_yoneda_observation
    (observed_port_signature Int)
    (observed_incident_contract_digest Int)))
))

(define-fun valid_entity_box ((box EntityMembraneBox)) Bool
  (and (>= (entity_id box) 1)
       (>= (containment_depth box) 0)
       (<= (containment_depth box) 16)
       (=> (not (has_parent box))
           (and (= (parent_entity_id box) 0)
                (= (containment_depth box) 0)))
       (=> (has_parent box)
           (and (>= (parent_entity_id box) 1)
                (not (= (parent_entity_id box) (entity_id box)))
                (>= (containment_depth box) 1)))))

(define-fun valid_parent_child_containment ((parent EntityMembraneBox) (child EntityMembraneBox)) Bool
  (and (valid_entity_box parent)
       (valid_entity_box child)
       (has_parent child)
       (= (parent_entity_id child) (entity_id parent))
       (= (containment_depth child) (+ (containment_depth parent) 1))))

;; Membrane-Separated Relationship: binds ONLY distinct entities across exposed ports over UTC [start, end]
(define-fun valid_membrane_relationship ((rel MembraneRelationshipEdge)) Bool
  (and (>= (rel_id rel) 1)
       (>= (rel_depth rel) 0)
       (<= (rel_depth rel) 16)
       (>= (subject_entity_id rel) 1)
       (>= (object_entity_id rel) 1)
       (not (= (subject_entity_id rel) (object_entity_id rel)))
       (>= (effective_start_utc rel) 0)
       (<= (effective_end_utc rel) 4294967295)
       (<= (effective_start_utc rel) (effective_end_utc rel))))

(define-fun sever_or_expire_membrane_relationship ((rel MembraneRelationshipEdge) (cut_utc Int)) MembraneRelationshipEdge
  (make_membrane_relationship
    (rel_id rel)
    (has_parent_rel rel)
    (parent_rel_id rel)
    (rel_depth rel)
    (subject_entity_id rel)
    (object_entity_id rel)
    (effective_start_utc rel)
    (ite (< cut_utc (effective_end_utc rel))
         (ite (>= cut_utc (effective_start_utc rel)) cut_utc (effective_start_utc rel))
         (effective_end_utc rel))
    (last_synced_utc rel)
    false))

;; Yoneda Black-Box External Projection: outside observers see ONLY membrane ports & incident contracts, NEVER private_interior_state!
(define-fun observe_black_box_externally ((box EntityMembraneBox) (incident_contracts_digest Int)) ExternalYonedaObservation
  (make_yoneda_observation
    (exposed_port_signature box)
    incident_contracts_digest))

;; Bitemporal Renewal-Sync Cascade: when subject entity appends a new slice at new_slice.valid_from_utc > rel.last_synced_utc
(define-fun relationship_requires_downstream_sync ((rel MembraneRelationshipEdge) (latest_subject_slice EntityTemporalSlice)) Bool
  (and (is_active rel)
       (= (subject_entity_id rel) (slice_owner_id latest_subject_slice))
       (> (valid_from_utc latest_subject_slice) (last_synced_utc rel))))

;; Pure-UTC Interval Accrual (`1,095`-Day = 94,608,000s Citizenship with `0.5x` Temp Cap at 365 Days = 31,536,000s, & Full-Time Study Exclusion)
(define-fun credited_temp_seconds ((raw_temp_seconds Int)) Int
  (let ((half_seconds (div raw_temp_seconds 2)))
    (ite (> half_seconds 31536000) 31536000 half_seconds)))

(define-fun counts_toward_skilled_work ((under_full_time_study_permit Bool) (authorized_work Bool)) Bool
  (and authorized_work (not under_full_time_study_permit)))

;; [PREMISES_END]
(declare-const entity_alpha EntityMembraneBox)
(declare-const entity_beta EntityMembraneBox)
(declare-const entity_alpha_mutated_interior EntityMembraneBox)
(declare-const sub_entity_child EntityMembraneBox)
(declare-const rel_alpha_beta MembraneRelationshipEdge)
(declare-const cut_timestamp_utc Int)
(declare-const incident_digest Int)
(declare-const old_slice EntityTemporalSlice)
(declare-const new_slice EntityTemporalSlice)
(declare-const raw_temp_presence_sec Int)
(declare-const pr_presence_sec Int)

(assert (valid_entity_box entity_alpha))
(assert (valid_entity_box entity_beta))
(assert (not (= (entity_id entity_alpha) (entity_id entity_beta))))
(assert (valid_parent_child_containment entity_alpha sub_entity_child))
(assert (valid_membrane_relationship rel_alpha_beta))
(assert (= (subject_entity_id rel_alpha_beta) (entity_id entity_alpha)))
(assert (= (object_entity_id rel_alpha_beta) (entity_id entity_beta)))
(assert (is_active rel_alpha_beta))

;; entity_alpha_mutated_interior has the exact same membrane ports as entity_alpha, but different private interior state!
(assert (= (entity_id entity_alpha_mutated_interior) (entity_id entity_alpha)))
(assert (= (has_parent entity_alpha_mutated_interior) (has_parent entity_alpha)))
(assert (= (parent_entity_id entity_alpha_mutated_interior) (parent_entity_id entity_alpha)))
(assert (= (containment_depth entity_alpha_mutated_interior) (containment_depth entity_alpha)))
(assert (= (exposed_port_signature entity_alpha_mutated_interior) (exposed_port_signature entity_alpha)))
(assert (not (= (private_interior_state entity_alpha_mutated_interior) (private_interior_state entity_alpha))))

;; Bitemporal append-only slice evolution on entity_alpha
(assert (= (slice_owner_id old_slice) (entity_id entity_alpha)))
(assert (= (slice_owner_id new_slice) (entity_id entity_alpha)))
(assert (<= (valid_from_utc old_slice) (last_synced_utc rel_alpha_beta)))
(assert (> (valid_from_utc new_slice) (last_synced_utc rel_alpha_beta)))
(assert (= (valid_until_utc old_slice) (valid_from_utc new_slice)))

(assert (>= raw_temp_presence_sec 0))
(assert (<= raw_temp_presence_sec 157788000))
(assert (>= pr_presence_sec 0))
(assert (<= pr_presence_sec 157788000))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. Acyclic Sub-Entity Place Graph (Child cannot contain its own Parent!):
  (not (valid_parent_child_containment sub_entity_child entity_alpha))
  (> (containment_depth sub_entity_child) (containment_depth entity_alpha))

  ;; 2. Membrane Cut-Set Criterion of Distinct Entityhood:
  ;; Severing or expiring the relationship contract leaves BOTH entities 100% valid and autonomous,
  ;; and mutating entity_alpha's private interior leaves entity_beta 100% untouched!
  (valid_entity_box entity_alpha)
  (valid_entity_box entity_beta)
  (valid_entity_box entity_alpha_mutated_interior)
  (valid_membrane_relationship (sever_or_expire_membrane_relationship rel_alpha_beta cut_timestamp_utc))
  (not (is_active (sever_or_expire_membrane_relationship rel_alpha_beta cut_timestamp_utc)))

  ;; 3. Yoneda Black-Box Observational Equivalence (Zero Interior Leakage Across Cell Membrane):
  (= (observe_black_box_externally entity_alpha incident_digest)
     (observe_black_box_externally entity_alpha_mutated_interior incident_digest))

  ;; 4. Bitemporal Contiguous History & Automatic Renewal-Sync Flagging on Subject Change:
  (not (relationship_requires_downstream_sync rel_alpha_beta old_slice))
  (relationship_requires_downstream_sync rel_alpha_beta new_slice)

  ;; 5. Pure-UTC Interval Accrual Cap & Study-Permit Exclusion Laws:
  (<= (credited_temp_seconds raw_temp_presence_sec) 31536000)
  (>= (+ (credited_temp_seconds raw_temp_presence_sec) pr_presence_sec) pr_presence_sec)
  (not (counts_toward_skilled_work true true))
)))
(check-sat)
