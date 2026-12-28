(set-logic ALL)

(define-fun valid_work_experience_cec_eligibility (
  (start_day Int)
  (end_exclusive_day Int)
  (hours_per_week_tenths Int)
  (authorized_under_full_time_study_permit Bool)
  (counts_toward_experience_class Bool)
) Bool
  (and (>= start_day 0)
       (< start_day end_exclusive_day)
       (>= hours_per_week_tenths 1)
       (<= hours_per_week_tenths 1680)
       (=> authorized_under_full_time_study_permit (not counts_toward_experience_class))))

(define-fun effective_cec_capped_weekly_hours_tenths (
  (hours_per_week_tenths Int)
  (counts_toward_experience_class Bool)
) Int
  (ite (not counts_toward_experience_class)
       0
       (ite (> hours_per_week_tenths 300) 300 hours_per_week_tenths)))

;; [PREMISES_END]
(declare-const w_start Int)
(declare-const w_end Int)
(declare-const w_hours Int)
(declare-const study_permit Bool)
(declare-const counts_cec Bool)

(assert (valid_work_experience_cec_eligibility w_start w_end w_hours study_permit counts_cec))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (or
  ;; 1. Work performed under a full-time study permit never contributes > 0 hours toward CEC
  (and study_permit (> (effective_cec_capped_weekly_hours_tenths w_hours counts_cec) 0))
  ;; 2. Qualifying weekly CEC hours are strictly bounded in [0, 30.0] hours/week ([0, 300] tenths)
  (< (effective_cec_capped_weekly_hours_tenths w_hours counts_cec) 0)
  (> (effective_cec_capped_weekly_hours_tenths w_hours counts_cec) 300)
))
(check-sat)
