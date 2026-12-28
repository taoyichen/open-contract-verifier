(set-logic ALL)

(declare-datatypes ((DossierStage 0)) (
  ((StageMonitoringPolicy)
   (StagePreparingEvidence)
   (StageEligibleInPool)
   (StageInvitationReceived)
   (StageApplicationSubmitted)
   (StageApplicationApproved)
   (StageClosedOrSuperseded))
))

(define-fun half_open_intervals_disjoint ((start_a Int) (end_a Int) (start_b Int) (end_b Int)) Bool
  (or (<= end_a start_b) (<= end_b start_a)))

(define-fun compute_temporary_credit_half_days ((temporary_raw_days Int)) Int
  (ite (> temporary_raw_days 730) 730 temporary_raw_days))

(define-fun compute_citizenship_effective_half_days ((permanent_resident_days Int) (temporary_raw_days Int)) Int
  (+ (* 2 permanent_resident_days) (compute_temporary_credit_half_days temporary_raw_days)))

(define-fun compute_citizenship_remaining_half_days ((permanent_resident_days Int) (temporary_raw_days Int)) Int
  (let ((effective (compute_citizenship_effective_half_days permanent_resident_days temporary_raw_days)))
    (ite (>= effective 2190) 0 (- 2190 effective))))

(define-fun dossier_requires_submitted_date ((stage DossierStage)) Bool
  (or (= stage StageApplicationSubmitted) (= stage StageApplicationApproved)))

(define-fun apply_mark_submitted_transition (
  (had_submitted_date Bool)
  (existing_submitted_day Int)
  (today_epoch_day Int)
) Int
  (ite had_submitted_date existing_submitted_day today_epoch_day))

;; [PREMISES_END]
(declare-const interval_a_start Int)
(declare-const interval_a_end Int)
(declare-const interval_b_start Int)
(declare-const interval_b_end Int)
(declare-const overlap_day Int)
(declare-const temp_days Int)
(declare-const pr_days Int)
(declare-const today_day Int)
(declare-const prior_sub_day Int)
(declare-const had_sub Bool)

(assert (< interval_a_start interval_a_end))
(assert (< interval_b_start interval_b_end))
(assert (half_open_intervals_disjoint interval_a_start interval_a_end interval_b_start interval_b_end))
(assert (>= temp_days 0))
(assert (<= temp_days 1825))
(assert (>= pr_days 0))
(assert (<= pr_days 1825))
(assert (> today_day 0))
(assert (> prior_sub_day 0))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (or
  ;; 1. Disjoint half-open [start, end) intervals cannot both contain any day `overlap_day`
  (and (>= overlap_day interval_a_start) (< overlap_day interval_a_end)
       (>= overlap_day interval_b_start) (< overlap_day interval_b_end))

  ;; 2. Temporary resident 0.5x credit never exceeds 365.0 days (730 half-days) and is never negative
  (< (compute_temporary_credit_half_days temp_days) 0)
  (> (compute_temporary_credit_half_days temp_days) 730)

  ;; 3. Temporary credit alone (when PR days = 0) can NEVER satisfy the 1,095-day (2,190 half-day) citizenship threshold
  (= (compute_citizenship_remaining_half_days 0 temp_days) 0)

  ;; 4. 1,095+ PR days (or 730 PR days + 730 temp raw days = 730 + 365.0 = 1,095.0 days) always achieves 0 remaining days
  (and (>= (+ (* 2 pr_days) (compute_temporary_credit_half_days temp_days)) 2190)
       (> (compute_citizenship_remaining_half_days pr_days temp_days) 0))

  ;; 5. Mark Submitted FSM transition always stamps a positive submitted date without overwriting an existing one
  (<= (apply_mark_submitted_transition had_sub prior_sub_day today_day) 0)
  (and had_sub (not (= (apply_mark_submitted_transition had_sub prior_sub_day today_day) prior_sub_day)))
))
(check-sat)
