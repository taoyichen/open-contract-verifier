(set-logic ALL)

(define-fun valid_exclusive_journal_line ((debit_minor_units Int) (credit_minor_units Int)) Bool
  (and (>= debit_minor_units 0)
       (>= credit_minor_units 0)
       (or (and (> debit_minor_units 0) (= credit_minor_units 0))
           (and (= debit_minor_units 0) (> credit_minor_units 0)))))

(define-fun valid_balanced_two_line_entry (
  (line1_debit Int) (line1_credit Int)
  (line2_debit Int) (line2_credit Int)
) Bool
  (and (valid_exclusive_journal_line line1_debit line1_credit)
       (valid_exclusive_journal_line line2_debit line2_credit)
       (= (+ line1_debit line2_debit) (+ line1_credit line2_credit))))

;; [PREMISES_END]
(declare-const d1 Int)
(declare-const c1 Int)
(declare-const d2 Int)
(declare-const c2 Int)

(assert (valid_balanced_two_line_entry d1 c1 d2 c2))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (or
  ;; 1. Net signed balance (debits - credits) of a valid entry can never deviate from 0
  (not (= (- (+ d1 d2) (+ c1 c2)) 0))
  ;; 2. Total balanced volume is strictly positive (zero-value empty entries are rejected)
  (<= (+ d1 d2) 0)
  ;; 3. Reversal entry (swapping debit <-> credit on every line) is also valid and brings cumulative net position to 0
  (not (valid_balanced_two_line_entry c1 d1 c2 d2))
  (not (= (- (+ d1 d2 c1 c2) (+ c1 c2 d1 d2)) 0))
))
(check-sat)
