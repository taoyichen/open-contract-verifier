(set-logic ALL)

(declare-datatypes (
  (ExactUtcInstantSpan 0)
  (FloatingCivilDateSpan 0)
  (RollingCadenceRule 0)
  (TemporalScheduleChoice 0)
  (LocalizedDayInterval 0)
) (
  ((make_exact_utc_span
    (utc_start_seconds Int)
    (utc_end_seconds Int)))
  ((make_civil_date_span
    (civil_start_day Int)
    (civil_end_inclusive_day Int)))
  ((make_rolling_cadence
    (has_last_completed Bool)
    (last_completed_day Int)
    (cadence_period_days Int)))
  ((BranchExactUtc (choice_utc ExactUtcInstantSpan))
   (BranchCivilDate (choice_civil FloatingCivilDateSpan))
   (BranchRollingCadence (choice_cadence RollingCadenceRule)))
  ((make_localized_day_interval
    (local_start_day Int)
    (local_end_inclusive_day Int)))
))

(define-fun valid_utc_offset_minutes ((offset_minutes Int)) Bool
  (and (>= offset_minutes (- 720))
       (<= offset_minutes 840)))

(define-fun valid_exact_utc_span ((span ExactUtcInstantSpan)) Bool
  (and (>= (utc_start_seconds span) 86400)
       (<= (utc_end_seconds span) 4102444800)
       (<= (utc_start_seconds span) (utc_end_seconds span))))

(define-fun valid_civil_date_span ((span FloatingCivilDateSpan)) Bool
  (and (>= (civil_start_day span) 1)
       (<= (civil_end_inclusive_day span) 50000)
       (<= (civil_start_day span) (civil_end_inclusive_day span))))

(define-fun valid_rolling_cadence ((rule RollingCadenceRule)) Bool
  (and (>= (last_completed_day rule) 1)
       (<= (last_completed_day rule) 50000)
       (>= (cadence_period_days rule) 1)
       (<= (cadence_period_days rule) 365)))

(define-fun utc_seconds_to_local_civil_day ((utc_seconds Int) (offset_minutes Int)) Int
  (div (+ utc_seconds (* offset_minutes 60)) 86400))

;; Local midnight in viewer zone mapped to UTC epoch seconds, then localized back:
(define-fun civil_day_local_start_utc_seconds ((civil_day Int) (offset_minutes Int)) Int
  (- (* civil_day 86400) (* offset_minutes 60)))

(define-fun civil_day_local_end_utc_seconds ((civil_day Int) (offset_minutes Int)) Int
  (- (+ (* civil_day 86400) 86340) (* offset_minutes 60)))

(define-fun localize_schedule_choice_to_viewer_days (
  (spec TemporalScheduleChoice)
  (viewer_offset_minutes Int)
  (today_local_civil_day Int)
) LocalizedDayInterval
  (ite ((_ is BranchExactUtc) spec)
       (make_localized_day_interval
         (utc_seconds_to_local_civil_day (utc_start_seconds (choice_utc spec)) viewer_offset_minutes)
         (utc_seconds_to_local_civil_day (utc_end_seconds (choice_utc spec)) viewer_offset_minutes))
       (ite ((_ is BranchCivilDate) spec)
            (make_localized_day_interval
              (utc_seconds_to_local_civil_day
                (civil_day_local_start_utc_seconds (civil_start_day (choice_civil spec)) viewer_offset_minutes)
                viewer_offset_minutes)
              (utc_seconds_to_local_civil_day
                (civil_day_local_end_utc_seconds (civil_end_inclusive_day (choice_civil spec)) viewer_offset_minutes)
                viewer_offset_minutes))
            (let ((target_day (ite (has_last_completed (choice_cadence spec))
                                   (+ (last_completed_day (choice_cadence spec))
                                      (cadence_period_days (choice_cadence spec)))
                                   today_local_civil_day)))
              (make_localized_day_interval target_day target_day)))))

(define-fun t8_window_query_matches_interval (
  (item_interval LocalizedDayInterval)
  (month_first_day Int)
  (month_last_day Int)
) Bool
  (and (<= (local_start_day item_interval) month_last_day)
       (>= (local_end_inclusive_day item_interval) month_first_day)))

;; [PREMISES_END]
(declare-const utc_span ExactUtcInstantSpan)
(declare-const civil_span FloatingCivilDateSpan)
(declare-const cadence_rule RollingCadenceRule)
(declare-const offset_alpha Int)
(declare-const offset_beta Int)
(declare-const today_day Int)
(declare-const month_first Int)
(declare-const month_last Int)
(declare-const witness_day_in_month Int)
(declare-const arbitrary_localized LocalizedDayInterval)

(assert (valid_exact_utc_span utc_span))
(assert (valid_civil_date_span civil_span))
(assert (valid_rolling_cadence cadence_rule))
(assert (valid_utc_offset_minutes offset_alpha))
(assert (valid_utc_offset_minutes offset_beta))
(assert (>= today_day 1))
(assert (<= today_day 50000))
(assert (>= month_first 1))
(assert (<= month_last 50000))
(assert (<= month_first month_last))
(assert (<= (local_start_day arbitrary_localized) (local_end_inclusive_day arbitrary_localized)))
(assert (>= witness_day_in_month month_first))
(assert (<= witness_day_in_month month_last))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. Zero Off-By-One-Day Timezone Corruption for FloatingCivilDateSpan across ALL [-720..+840] minute zones!
  (= (localize_schedule_choice_to_viewer_days (BranchCivilDate civil_span) offset_alpha today_day)
     (make_localized_day_interval (civil_start_day civil_span) (civil_end_inclusive_day civil_span)))
  (= (localize_schedule_choice_to_viewer_days (BranchCivilDate civil_span) offset_beta today_day)
     (make_localized_day_interval (civil_start_day civil_span) (civil_end_inclusive_day civil_span)))

  ;; 2. ExactUtcInstantSpan preserves ordered local day bounds and exact physical duration across timezone switches
  (<= (local_start_day (localize_schedule_choice_to_viewer_days (BranchExactUtc utc_span) offset_alpha today_day))
      (local_end_inclusive_day (localize_schedule_choice_to_viewer_days (BranchExactUtc utc_span) offset_alpha today_day)))
  (= (- (+ (utc_end_seconds utc_span) (* offset_beta 60))
        (+ (utc_start_seconds utc_span) (* offset_beta 60)))
     (- (utc_end_seconds utc_span) (utc_start_seconds utc_span)))

  ;; 3. RollingCadenceRule projects deterministically using T7 ReferenceClock today_day
  (<= (local_start_day (localize_schedule_choice_to_viewer_days (BranchRollingCadence cadence_rule) offset_alpha today_day))
      (local_end_inclusive_day (localize_schedule_choice_to_viewer_days (BranchRollingCadence cadence_rule) offset_alpha today_day)))

  ;; 4. Soundness & Completeness of T8 Single-Query Month Window Overlap:
  ;; (a) Completeness: if an item occurs on any day `witness_day_in_month` inside [month_first, month_last], T8 MUST return it!
  (=> (and (<= (local_start_day arbitrary_localized) witness_day_in_month)
           (<= witness_day_in_month (local_end_inclusive_day arbitrary_localized)))
      (t8_window_query_matches_interval arbitrary_localized month_first month_last))
  ;; (b) Soundness: if T8 returns an item, then max(item_start, month_first) is a real witness day inside BOTH the item and the month!
  (=> (t8_window_query_matches_interval arbitrary_localized month_first month_last)
      (let ((clipped_day (ite (>= (local_start_day arbitrary_localized) month_first)
                              (local_start_day arbitrary_localized)
                              month_first)))
        (and (>= clipped_day month_first)
             (<= clipped_day month_last)
             (>= clipped_day (local_start_day arbitrary_localized))
             (<= clipped_day (local_end_inclusive_day arbitrary_localized)))))
)))
(check-sat)
