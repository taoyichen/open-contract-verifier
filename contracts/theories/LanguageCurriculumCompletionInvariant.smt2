(set-logic ALL)

(define-fun valid_curriculum_slot ((level_number Int) (lesson_number Int)) Bool
  (and (>= level_number 1) (<= level_number 5)
       (>= lesson_number 1) (<= lesson_number 30)))

(define-fun deterministic_lesson_ordinal ((level_number Int) (lesson_number Int)) Int
  (+ (* (- level_number 1) 30) lesson_number))

(define-fun valid_lesson_completion_state (
  (speaking_done Bool)
  (reading_done Bool)
  (voice_coach_done Bool)
  (has_completed_timestamp Bool)
  (completed_epoch_seconds Int)
) Bool
  (and (= has_completed_timestamp (and speaking_done reading_done voice_coach_done))
       (=> has_completed_timestamp (> completed_epoch_seconds 0))
       (=> (not has_completed_timestamp) (= completed_epoch_seconds 0))))

;; [PREMISES_END]
(declare-const lvl_a Int)
(declare-const lsn_a Int)
(declare-const lvl_b Int)
(declare-const lsn_b Int)
(declare-const spk Bool)
(declare-const rdg Bool)
(declare-const vc Bool)
(declare-const has_ts Bool)
(declare-const ts_sec Int)

(assert (valid_curriculum_slot lvl_a lsn_a))
(assert (valid_curriculum_slot lvl_b lsn_b))
(assert (valid_lesson_completion_state spk rdg vc has_ts ts_sec))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (or
  ;; 1. Deterministic ordinal maps strictly into [1..150]
  (< (deterministic_lesson_ordinal lvl_a lsn_a) 1)
  (> (deterministic_lesson_ordinal lvl_a lsn_a) 150)
  ;; 2. Bijection: distinct (level, lesson) pairs never collide on the same ordinal
  (and (= (deterministic_lesson_ordinal lvl_a lsn_a) (deterministic_lesson_ordinal lvl_b lsn_b))
       (or (not (= lvl_a lvl_b)) (not (= lsn_a lsn_b))))
  ;; 3. Unchecking any one of Speaking, Reading, or Voice Coach strictly clears completed timestamp to 0
  (and (or (not spk) (not rdg) (not vc)) (> ts_sec 0))
  ;; 4. Completing all three checkboxes strictly requires a positive completion timestamp
  (and spk rdg vc (<= ts_sec 0))
))
(check-sat)
