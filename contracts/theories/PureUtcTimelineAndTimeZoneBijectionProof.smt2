(set-logic ALL)

;; ============================================================================
;; Pure UTC Interval Algebra & IANA Timezone Boundary Bijection Proof
;; - ONE time representation everywhere underneath: [start_utc_seconds, end_utc_seconds]
;; - Point event: start_utc_seconds == end_utc_seconds (duration == 0)
;; - Multi-day or timed span: start_utc_seconds < end_utc_seconds
;; - Repeating rhythm: concrete UTC events linked by series_group_id
;; - User operates in active timezone (e.g. Beijing Time Asia/Shanghai = +28800s);
;;   UI/input boundary translates local <-> UTC losslessly via tzdb offset table!
;; ============================================================================

(declare-datatypes ((UtcTimelineEvent 0)) (
  ((make_utc_event
    (event_id Int)
    (series_group_id Int)
    (start_utc_seconds Int)
    (end_utc_seconds Int)
    (is_completed Bool)))
))

(define-fun valid_iana_utc_offset_seconds ((offset_seconds Int)) Bool
  (and (>= offset_seconds (- 43200))
       (<= offset_seconds 50400)))

(define-fun valid_utc_event ((ev UtcTimelineEvent)) Bool
  (and (>= (start_utc_seconds ev) 0)
       (<= (end_utc_seconds ev) 4294967295)
       (<= (start_utc_seconds ev) (end_utc_seconds ev))))

(define-fun translate_operator_local_to_utc ((operator_local_seconds Int) (active_offset_seconds Int)) Int
  (- operator_local_seconds active_offset_seconds))

(define-fun translate_utc_to_operator_local ((stored_utc_seconds Int) (active_offset_seconds Int)) Int
  (+ stored_utc_seconds active_offset_seconds))

(define-fun event_duration_seconds ((ev UtcTimelineEvent)) Int
  (- (end_utc_seconds ev) (start_utc_seconds ev)))

(define-fun allen_utc_window_overlaps (
  (ev UtcTimelineEvent)
  (window_start_utc Int)
  (window_end_utc Int)
) Bool
  (and (<= (start_utc_seconds ev) window_end_utc)
       (>= (end_utc_seconds ev) window_start_utc)))

(define-fun complete_single_occurrence ((ev UtcTimelineEvent)) UtcTimelineEvent
  (make_utc_event
    (event_id ev)
    (series_group_id ev)
    (start_utc_seconds ev)
    (end_utc_seconds ev)
    true))

;; [PREMISES_END]
(declare-const beijing_offset_seconds Int)
(declare-const arbitrary_offset_seconds Int)
(declare-const user_entered_local_start Int)
(declare-const user_entered_local_end Int)
(declare-const point_event UtcTimelineEvent)
(declare-const span_event UtcTimelineEvent)
(declare-const series_occurrence_1 UtcTimelineEvent)
(declare-const series_occurrence_2 UtcTimelineEvent)
(declare-const month_window_start_utc Int)
(declare-const month_window_end_utc Int)
(declare-const witness_utc_instant Int)

(assert (= beijing_offset_seconds 28800))
(assert (valid_iana_utc_offset_seconds arbitrary_offset_seconds))
(assert (>= user_entered_local_start 86400))
(assert (<= user_entered_local_end 4102444800))
(assert (<= user_entered_local_start user_entered_local_end))

(assert (valid_utc_event point_event))
(assert (= (start_utc_seconds point_event) (end_utc_seconds point_event)))
(assert (valid_utc_event span_event))

(assert (valid_utc_event series_occurrence_1))
(assert (valid_utc_event series_occurrence_2))
(assert (= (series_group_id series_occurrence_1) (series_group_id series_occurrence_2)))
(assert (not (= (event_id series_occurrence_1) (event_id series_occurrence_2))))
(assert (not (is_completed series_occurrence_2)))

(assert (>= month_window_start_utc 0))
(assert (<= month_window_end_utc 4294967295))
(assert (<= month_window_start_utc month_window_end_utc))
(assert (>= witness_utc_instant month_window_start_utc))
(assert (<= witness_utc_instant month_window_end_utc))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. Exact Bijection Between Operator Local Time (e.g. Beijing 20:00 = UTC+8) and Stored Pure UTC:
  (= (translate_utc_to_operator_local
       (translate_operator_local_to_utc user_entered_local_start beijing_offset_seconds)
       beijing_offset_seconds)
     user_entered_local_start)
  (= (translate_utc_to_operator_local
       (translate_operator_local_to_utc user_entered_local_start arbitrary_offset_seconds)
       arbitrary_offset_seconds)
     user_entered_local_start)
  (= (translate_operator_local_to_utc
       (translate_utc_to_operator_local (start_utc_seconds span_event) arbitrary_offset_seconds)
       arbitrary_offset_seconds)
     (start_utc_seconds span_event))

  ;; 2. Zero-Duration Point Events & Multi-Day Spans Preserve Exact Duration Across All Timezones:
  (= (event_duration_seconds point_event) 0)
  (= (- (translate_utc_to_operator_local (end_utc_seconds point_event) arbitrary_offset_seconds)
        (translate_utc_to_operator_local (start_utc_seconds point_event) arbitrary_offset_seconds))
     0)
  (= (- (translate_utc_to_operator_local (end_utc_seconds span_event) arbitrary_offset_seconds)
        (translate_utc_to_operator_local (start_utc_seconds span_event) arbitrary_offset_seconds))
     (event_duration_seconds span_event))

  ;; 3. Soundness & Completeness of the Single Pure-UTC Window Overlap Inequality:
  (=> (and (<= (start_utc_seconds span_event) witness_utc_instant)
           (<= witness_utc_instant (end_utc_seconds span_event)))
      (allen_utc_window_overlaps span_event month_window_start_utc month_window_end_utc))
  (=> (allen_utc_window_overlaps span_event month_window_start_utc month_window_end_utc)
      (let ((clipped_instant (ite (>= (start_utc_seconds span_event) month_window_start_utc)
                                  (start_utc_seconds span_event)
                                  month_window_start_utc)))
        (and (>= clipped_instant month_window_start_utc)
             (<= clipped_instant month_window_end_utc)
             (>= clipped_instant (start_utc_seconds span_event))
             (<= clipped_instant (end_utc_seconds span_event)))))

  ;; 4. Series-Linked Repeating Occurrences Mutate Independently Without Corrupting Siblings:
  (is_completed (complete_single_occurrence series_occurrence_1))
  (not (is_completed series_occurrence_2))
  (= (series_group_id (complete_single_occurrence series_occurrence_1))
     (series_group_id series_occurrence_2))
)))
(check-sat)
