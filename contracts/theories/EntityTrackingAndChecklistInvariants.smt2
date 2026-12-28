(set-logic ALL)

(define-fun valid_tracked_record_supersession (
  (record_id String)
  (has_superseded_by Bool)
  (superseded_by_id String)
) Bool
  (and (>= (str.len record_id) 8)
       (=> has_superseded_by
           (and (>= (str.len superseded_by_id) 8)
                (not (= record_id superseded_by_id))))
       (=> (not has_superseded_by)
           (= (str.len superseded_by_id) 0))))

(define-fun valid_tracked_relationship_endpoints (
  (source_record_id String)
  (has_institution Bool)
  (institution_id String)
  (has_target_record Bool)
  (target_record_id String)
) Bool
  (and (>= (str.len source_record_id) 8)
       (or has_institution has_target_record)
       (=> has_institution (>= (str.len institution_id) 8))
       (=> has_target_record
           (and (>= (str.len target_record_id) 8)
                (not (= source_record_id target_record_id))))))

(define-fun next_visited_epoch_days_on_toggle (
  (was_updated Bool)
  (now_updated Bool)
  (previous_visited_day Int)
  (today_day Int)
) Int
  (ite (and (not was_updated) now_updated)
       today_day
       previous_visited_day))

(define-fun bulk_flag_needs_update_status ((relationship_linked_to_renewed_record Bool) (prior_updated Bool)) Bool
  (ite relationship_linked_to_renewed_record false prior_updated))

;; [PREMISES_END]
(declare-const rec_id String)
(declare-const has_sup Bool)
(declare-const sup_id String)
(declare-const src_id String)
(declare-const has_inst Bool)
(declare-const inst_id String)
(declare-const has_tgt Bool)
(declare-const tgt_id String)
(declare-const prev_visit Int)
(declare-const today Int)

(assert (valid_tracked_record_supersession rec_id has_sup sup_id))
(assert (valid_tracked_relationship_endpoints src_id has_inst inst_id has_tgt tgt_id))
(assert (>= prev_visit 0))
(assert (> today prev_visit))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (or
  ;; 1. A record can never supersede itself
  (and has_sup (= rec_id sup_id))
  ;; 2. A relationship can never have zero endpoints or link a record to itself
  (and (not has_inst) (not has_tgt))
  (and has_tgt (= src_id tgt_id))
  ;; 3. Toggling FALSE -> TRUE ("Mark Visited / Updated") always stamps today's date
  (not (= (next_visited_epoch_days_on_toggle false true prev_visit today) today))
  ;; 4. 1-click "Renewed / Changed: Flag All Linked as Needs Update" always clears isUpdatedAndCurrent on linked items
  (bulk_flag_needs_update_status true true)
  (bulk_flag_needs_update_status true false)
))
(check-sat)
