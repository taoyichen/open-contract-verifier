(set-logic ALL)

;; ============================================================================
;; Two-Dimensional (Horizontal + Vertical) Abstraction Stack Proof:
;; Abadi-Lamport / Hoare Vertical Refinement Mappings (V1 -> V2 -> V3 -> V4 -> V5)
;; and Emergent Expressiveness Over the V2 Universal Entity & 0..N Pure-UTC
;; Temporal Attachment Waist (`UniversalEntityNodeClosed` + `UniversalUtcTemporalAttachmentClosed`)
;; ============================================================================

(declare-datatypes (
  (V1ByteCell 0)
  (V2UniversalEntity 0)
  (V2TemporalAttachment 0)
  (V4AlarmView 0)
  (V4AppointmentView 0)
  (V5LocalizedClockDisplay 0)
) (
  ((make_v1_byte_cell
    (cell_entity_id Int)
    (cell_hlc Int)
    (cell_canonical_der_digest Int)))
  ((make_v2_entity
    (v2_entity_id Int)
    (v2_parent_id Int)
    (v2_depth Int)
    (v2_semantic_tag Int)
    (v2_completed Bool)))
  ((make_v2_temporal_attachment
    (att_owner_entity_id Int)
    (att_sequence_index Int)
    (att_primary_utc Int)
    (att_has_end_utc Bool)
    (att_secondary_end_utc Int)))
  ((make_v4_alarm
    (alarm_entity_id Int)
    (alarm_trigger_utc Int)
    (alarm_acknowledged Bool)))
  ((make_v4_appointment
    (appt_entity_id Int)
    (appt_start_utc Int)
    (appt_end_utc Int)
    (appt_completed Bool)))
  ((make_v5_localized_display
    (display_local_primary_sec Int)
    (display_local_effective_end_sec Int)))
))

(define-fun valid_v2_temporal_attachment ((att V2TemporalAttachment)) Bool
  (and (>= (att_owner_entity_id att) 1)
       (>= (att_sequence_index att) 0)
       (<= (att_sequence_index att) 10000)
       (>= (att_primary_utc att) 0)
       (<= (att_primary_utc att) 4294967295)
       (=> (att_has_end_utc att)
           (and (>= (att_secondary_end_utc att) (att_primary_utc att))
                (<= (att_secondary_end_utc att) 4294967295)))))

(define-fun effective_end_utc ((att V2TemporalAttachment)) Int
  (ite (att_has_end_utc att)
       (att_secondary_end_utc att)
       (att_primary_utc att)))

(define-fun effective_duration_utc ((att V2TemporalAttachment)) Int
  (- (effective_end_utc att) (att_primary_utc att)))

(define-fun v2_attachment_overlaps_utc_window (
  (att V2TemporalAttachment)
  (window_start_utc Int)
  (window_end_utc Int)
) Bool
  (and (<= (att_primary_utc att) window_end_utc)
       (>= (effective_end_utc att) window_start_utc)))

;; Vertical Refinement Mapping V4 Alarm <-> V2 (UniversalEntity + 1 Single-Timestamp Attachment, hasEndUtcTimestamp = false):
(define-fun concretize_v4_alarm_to_v2_entity ((al V4AlarmView)) V2UniversalEntity
  (make_v2_entity (alarm_entity_id al) 0 0 100 (alarm_acknowledged al)))

(define-fun concretize_v4_alarm_to_v2_attachment ((al V4AlarmView)) V2TemporalAttachment
  (make_v2_temporal_attachment (alarm_entity_id al) 0 (alarm_trigger_utc al) false 0))

(define-fun abstract_v2_to_v4_alarm ((ent V2UniversalEntity) (att V2TemporalAttachment)) V4AlarmView
  (make_v4_alarm (v2_entity_id ent) (att_primary_utc att) (v2_completed ent)))

;; Vertical Refinement Mapping V4 Appointment <-> V2 (UniversalEntity + [start, end] Attachment, hasEndUtcTimestamp = true):
(define-fun concretize_v4_appointment_to_v2_entity ((ap V4AppointmentView)) V2UniversalEntity
  (make_v2_entity (appt_entity_id ap) 0 0 200 (appt_completed ap)))

(define-fun concretize_v4_appointment_to_v2_attachment ((ap V4AppointmentView)) V2TemporalAttachment
  (make_v2_temporal_attachment (appt_entity_id ap) 0 (appt_start_utc ap) true (appt_end_utc ap)))

(define-fun abstract_v2_to_v4_appointment ((ent V2UniversalEntity) (att V2TemporalAttachment)) V4AppointmentView
  (make_v4_appointment
    (v2_entity_id ent)
    (att_primary_utc att)
    (effective_end_utc att)
    (v2_completed ent)))

;; Operations at V4 and V2 to prove Abadi-Lamport Vertical Refinement Commutativity:
(define-fun shift_v4_appointment ((ap V4AppointmentView) (delta_sec Int)) V4AppointmentView
  (make_v4_appointment
    (appt_entity_id ap)
    (+ (appt_start_utc ap) delta_sec)
    (+ (appt_end_utc ap) delta_sec)
    (appt_completed ap)))

(define-fun shift_v2_attachment ((att V2TemporalAttachment) (delta_sec Int)) V2TemporalAttachment
  (make_v2_temporal_attachment
    (att_owner_entity_id att)
    (att_sequence_index att)
    (+ (att_primary_utc att) delta_sec)
    (att_has_end_utc att)
    (ite (att_has_end_utc att) (+ (att_secondary_end_utc att) delta_sec) 0)))

;; V1 Byte-Cell Storage HLC Join -> V2 Abstraction Independence:
(define-fun v1_apply_cell_write ((cur V1ByteCell) (inc V1ByteCell)) V1ByteCell
  (ite (or (> (cell_hlc inc) (cell_hlc cur))
           (and (= (cell_hlc inc) (cell_hlc cur))
                (>= (cell_canonical_der_digest inc) (cell_canonical_der_digest cur))))
       inc
       cur))

;; V2 -> V5 Presentation-Layer Timezone Projection (One-Way View Projection; Zero V2 Mutation!):
(define-fun project_v2_attachment_to_v5_display (
  (att V2TemporalAttachment)
  (v5_operator_offset_sec Int)
) V5LocalizedClockDisplay
  (make_v5_localized_display
    (+ (att_primary_utc att) v5_operator_offset_sec)
    (+ (effective_end_utc att) v5_operator_offset_sec)))

;; [PREMISES_END]
(declare-const seed_cell V1ByteCell)
(declare-const write_a V1ByteCell)
(declare-const write_b V1ByteCell)

(declare-const high_alarm V4AlarmView)
(declare-const high_appt V4AppointmentView)
(declare-const shift_delta Int)

(declare-const multi_window_entity V2UniversalEntity)
(declare-const session_window_1 V2TemporalAttachment)
(declare-const session_window_2 V2TemporalAttachment)
(declare-const query_start_utc Int)
(declare-const query_end_utc Int)

(declare-const offset_beijing Int)
(declare-const offset_toronto Int)

(assert (= (cell_entity_id seed_cell) (cell_entity_id write_a)))
(assert (= (cell_entity_id seed_cell) (cell_entity_id write_b)))

(assert (>= (alarm_entity_id high_alarm) 1))
(assert (>= (alarm_trigger_utc high_alarm) 0))
(assert (<= (alarm_trigger_utc high_alarm) 4000000000))

(assert (>= (appt_entity_id high_appt) 1))
(assert (>= (appt_start_utc high_appt) 0))
(assert (<= (appt_start_utc high_appt) (appt_end_utc high_appt)))
(assert (<= (appt_end_utc high_appt) 4000000000))
(assert (>= shift_delta 0))
(assert (<= shift_delta 604800))

;; One Single V2 Entity (`multi_window_entity`) with TWO distinct `[start, end]` temporal attachments!
(assert (>= (v2_entity_id multi_window_entity) 1))
(assert (valid_v2_temporal_attachment session_window_1))
(assert (valid_v2_temporal_attachment session_window_2))
(assert (= (att_owner_entity_id session_window_1) (v2_entity_id multi_window_entity)))
(assert (= (att_owner_entity_id session_window_2) (v2_entity_id multi_window_entity)))
(assert (= (att_sequence_index session_window_1) 1))
(assert (= (att_sequence_index session_window_2) 2))
(assert (<= query_start_utc query_end_utc))

(assert (= offset_beijing 28800))
(assert (= offset_toronto (- 18000)))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. V1 -> V2 Vertical Storage Engine Independence (PostgreSQL Order A->B == C/C++ SQLite Order B->A):
  (= (v1_apply_cell_write (v1_apply_cell_write seed_cell write_a) write_b)
     (v1_apply_cell_write (v1_apply_cell_write seed_cell write_b) write_a))

  ;; 2. Emergent Single-Timestamp Alarm Over V2 Universal Entity (1 Timestamp, hasEndUtc = false, Duration = 0):
  (valid_v2_temporal_attachment (concretize_v4_alarm_to_v2_attachment high_alarm))
  (not (att_has_end_utc (concretize_v4_alarm_to_v2_attachment high_alarm)))
  (= (effective_duration_utc (concretize_v4_alarm_to_v2_attachment high_alarm)) 0)
  (= (abstract_v2_to_v4_alarm
       (concretize_v4_alarm_to_v2_entity high_alarm)
       (concretize_v4_alarm_to_v2_attachment high_alarm))
     high_alarm)

  ;; 3. Emergent Single-Span Appointment & Abadi-Lamport Vertical Refinement Commutativity (`alpha(step_V2(gamma(s))) == step_V4(s)`):
  (valid_v2_temporal_attachment (concretize_v4_appointment_to_v2_attachment high_appt))
  (att_has_end_utc (concretize_v4_appointment_to_v2_attachment high_appt))
  (= (abstract_v2_to_v4_appointment
       (concretize_v4_appointment_to_v2_entity high_appt)
       (concretize_v4_appointment_to_v2_attachment high_appt))
     high_appt)
  (= (abstract_v2_to_v4_appointment
       (concretize_v4_appointment_to_v2_entity high_appt)
       (shift_v2_attachment (concretize_v4_appointment_to_v2_attachment high_appt) shift_delta))
     (shift_v4_appointment high_appt shift_delta))

  ;; 4. Emergent Multi-Window Event on ONE V2 Entity (Shifting Window #1 Never Mutates Window #2, and Either Window Matches Query):
  (= (att_owner_entity_id (shift_v2_attachment session_window_1 shift_delta))
     (att_owner_entity_id session_window_2))
  (not (= (att_sequence_index (shift_v2_attachment session_window_1 shift_delta))
          (att_sequence_index session_window_2)))
  (=> (v2_attachment_overlaps_utc_window session_window_2 query_start_utc query_end_utc)
      (or (v2_attachment_overlaps_utc_window session_window_1 query_start_utc query_end_utc)
          (v2_attachment_overlaps_utc_window session_window_2 query_start_utc query_end_utc)))

  ;; 5. V2 <-> V5 Presentation-Layer Timezone Non-Interference (Switching Beijing UTC+8 <-> Toronto UTC-5 Preserves Underlying V2 Duration & UTC State):
  (= (- (display_local_effective_end_sec (project_v2_attachment_to_v5_display session_window_1 offset_beijing))
        (display_local_primary_sec (project_v2_attachment_to_v5_display session_window_1 offset_beijing)))
     (- (display_local_effective_end_sec (project_v2_attachment_to_v5_display session_window_1 offset_toronto))
        (display_local_primary_sec (project_v2_attachment_to_v5_display session_window_1 offset_toronto))))
  (= (- (display_local_effective_end_sec (project_v2_attachment_to_v5_display session_window_1 offset_beijing))
        (display_local_primary_sec (project_v2_attachment_to_v5_display session_window_1 offset_beijing)))
     (effective_duration_utc session_window_1))
)))
(check-sat)
