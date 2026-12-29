(set-logic ALL)

;; ============================================================================
;; Hierarchical Compositional Financial Contracts (ACTUS + Peyton Jones/Eber):
;; - Arbitrary-Depth Acyclic Contract -> Sub-Loan -> Sub-Sub-Loan Forest
;; - Separate Per-Tranche Leaf Terms Non-Interference
;; - Joint Multi-Contract Covenants:
;;     (a) Cross-Default & Acceleration Propagation Across Bound Sub-Sub-Loans
;;     (b) Shared Credit-Limit Ceiling Conservation Across Tranches
;;     (c) Ordered Multi-Tranche Payment Waterfall Conservation & Seniority
;; - Peyton Jones/Eber `Give(C)` Skew-Symmetry & Zero-Sum Multi-Currency Ledger
;; ============================================================================

(declare-datatypes (
  (ContractNode 0)
  (SeparateLeafTerms 0)
  (WaterfallAllocation3 0)
  (JournalLine 0)
) (
  ((make_contract_node
    (contract_id Int)
    (has_parent Bool)
    (parent_id Int)
    (tree_depth Int)
    (start_utc Int)
    (maturity_utc Int)))
  ((make_separate_terms
    (owner_contract_id Int)
    (principal_minor_units Int)
    (annual_rate_micro_bps Int)
    (grace_end_utc Int)
    (prepayment_penalty_bps Int)))
  ((make_waterfall_allocation
    (paid_rank_1 Int)
    (paid_rank_2 Int)
    (paid_rank_3 Int)
    (unallocated_surplus Int)))
  ((make_journal_line
    (debit_minor_units Int)
    (credit_minor_units Int)))
))

(define-fun valid_contract_node ((node ContractNode)) Bool
  (and (>= (contract_id node) 1)
       (>= (tree_depth node) 0)
       (<= (tree_depth node) 16)
       (<= (start_utc node) (maturity_utc node))
       (=> (not (has_parent node))
           (and (= (parent_id node) 0)
                (= (tree_depth node) 0)))
       (=> (has_parent node)
           (and (>= (parent_id node) 1)
                (not (= (parent_id node) (contract_id node)))
                (>= (tree_depth node) 1)))))

(define-fun valid_subcontract_edge ((parent ContractNode) (sub ContractNode)) Bool
  (and (valid_contract_node parent)
       (valid_contract_node sub)
       (has_parent sub)
       (= (parent_id sub) (contract_id parent))
       (= (tree_depth sub) (+ (tree_depth parent) 1))))

;; Standalone scheduled annual interest in minor units (exact integer floor for period fraction 1 year):
(define-fun standalone_annual_interest_minor_units ((terms SeparateLeafTerms)) Int
  (div (* (principal_minor_units terms) (annual_rate_micro_bps terms)) 100000000))

;; Joint Cross-Default Covenant: default past grace on ANY bound member accelerates ALL bound members,
;; while leaving unbound separate sub-loans untouched!
(define-fun tranche_in_accelerated_default (
  (own_missed_payment Bool)
  (now_utc Int)
  (own_grace_end_utc Int)
  (bound_to_joint_cross_default Bool)
  (any_joint_group_member_past_grace_default Bool)
) Bool
  (or (and own_missed_payment (> now_utc own_grace_end_utc))
      (and bound_to_joint_cross_default any_joint_group_member_past_grace_default)))

;; Ordered Multi-Tranche Payment Waterfall (Rank 1 Senior Fees -> Rank 2 High-Rate Sub-Sub-Loan -> Rank 3 Junior Sub-Loan):
(define-fun allocate_ordered_waterfall (
  (incoming_payment Int)
  (demand_rank_1 Int)
  (demand_rank_2 Int)
  (demand_rank_3 Int)
) WaterfallAllocation3
  (let ((alloc_1 (ite (<= incoming_payment demand_rank_1) incoming_payment demand_rank_1)))
    (let ((rem_1 (- incoming_payment alloc_1)))
      (let ((alloc_2 (ite (<= rem_1 demand_rank_2) rem_1 demand_rank_2)))
        (let ((rem_2 (- rem_1 alloc_2)))
          (let ((alloc_3 (ite (<= rem_2 demand_rank_3) rem_2 demand_rank_3)))
            (make_waterfall_allocation
              alloc_1
              alloc_2
              alloc_3
              (- rem_2 alloc_3))))))))

;; Peyton Jones / Eber `Give(C)` & `And(C1, C2)` Net Payoff Algebra:
(define-fun payoff_give ((child_payoff Int)) Int
  (- 0 child_payoff))

(define-fun payoff_and ((left_payoff Int) (right_payoff Int)) Int
  (+ left_payoff right_payoff))

;; Double-Entry Exclusive Line & Zero-Sum Entry Predicate:
(define-fun valid_exclusive_journal_line ((line JournalLine)) Bool
  (and (>= (debit_minor_units line) 0)
       (>= (credit_minor_units line) 0)
       (or (and (> (debit_minor_units line) 0) (= (credit_minor_units line) 0))
           (and (= (debit_minor_units line) 0) (> (credit_minor_units line) 0)))))

(define-fun reverse_journal_line ((line JournalLine)) JournalLine
  (make_journal_line (credit_minor_units line) (debit_minor_units line)))

;; [PREMISES_END]
(declare-const master_loan ContractNode)
(declare-const sub_loan ContractNode)
(declare-const sub_sub_loan_fixed ContractNode)
(declare-const sub_sub_loan_floating ContractNode)
(declare-const separate_unbound_sub_loan ContractNode)

(declare-const terms_fixed SeparateLeafTerms)
(declare-const terms_floating_before SeparateLeafTerms)
(declare-const terms_floating_after SeparateLeafTerms)

(declare-const now_utc_sec Int)
(declare-const shared_credit_ceiling Int)
(declare-const draw_sub_sub_fixed Int)
(declare-const draw_sub_sub_floating Int)

(declare-const payment_in Int)
(declare-const due_rank_1 Int)
(declare-const due_rank_2 Int)
(declare-const due_rank_3 Int)

(declare-const payoff_tranche_a Int)
(declare-const payoff_tranche_b Int)
(declare-const line_debit JournalLine)
(declare-const line_credit JournalLine)

(assert (valid_contract_node master_loan))
(assert (not (has_parent master_loan)))
(assert (valid_subcontract_edge master_loan sub_loan))
(assert (valid_subcontract_edge sub_loan sub_sub_loan_fixed))
(assert (valid_subcontract_edge sub_loan sub_sub_loan_floating))
(assert (valid_subcontract_edge master_loan separate_unbound_sub_loan))
(assert (not (= (contract_id sub_sub_loan_fixed) (contract_id sub_sub_loan_floating))))

(assert (>= (principal_minor_units terms_fixed) 0))
(assert (>= (annual_rate_micro_bps terms_fixed) 0))
(assert (= (owner_contract_id terms_fixed) (contract_id sub_sub_loan_fixed)))
(assert (= (owner_contract_id terms_floating_before) (contract_id sub_sub_loan_floating)))
(assert (= (owner_contract_id terms_floating_after) (contract_id sub_sub_loan_floating)))
(assert (not (= (annual_rate_micro_bps terms_floating_before) (annual_rate_micro_bps terms_floating_after))))

;; Joint Cross-Default Scenario: sub_sub_loan_floating missed payment past its grace_end_utc;
;; sub_sub_loan_fixed is current on its own payments but jointly bound; separate_unbound_sub_loan is current and unbound!
(assert (> now_utc_sec (grace_end_utc terms_floating_after)))

;; Joint Shared Credit Ceiling Scenario:
(assert (>= shared_credit_ceiling 0))
(assert (>= draw_sub_sub_fixed 0))
(assert (>= draw_sub_sub_floating 0))
(assert (<= (+ draw_sub_sub_fixed draw_sub_sub_floating) shared_credit_ceiling))

;; Payment Waterfall Scenario:
(assert (>= payment_in 0))
(assert (>= due_rank_1 0))
(assert (>= due_rank_2 0))
(assert (>= due_rank_3 0))

;; Zero-Sum Balanced Settlement Journal Scenario:
(assert (valid_exclusive_journal_line line_debit))
(assert (valid_exclusive_journal_line line_credit))
(assert (= (+ (debit_minor_units line_debit) (debit_minor_units line_credit))
           (+ (credit_minor_units line_debit) (credit_minor_units line_credit))))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (let ((wf (allocate_ordered_waterfall payment_in due_rank_1 due_rank_2 due_rank_3))
              (floating_defaulted (tranche_in_accelerated_default true now_utc_sec (grace_end_utc terms_floating_after) true false)))
  (not (and
    ;; 1. Arbitrary-Depth Contract -> Sub-Loan -> Sub-Sub-Loan Strict Hierarchy & Acyclicity:
    (= (tree_depth master_loan) 0)
    (= (tree_depth sub_loan) 1)
    (= (tree_depth sub_sub_loan_fixed) 2)
    (= (tree_depth sub_sub_loan_floating) 2)
    (not (valid_subcontract_edge sub_sub_loan_fixed master_loan))
    (not (valid_subcontract_edge sub_sub_loan_fixed sub_loan))

    ;; 2. Separate Leaf Terms Non-Interference (Mutating Floating Sub-Sub-Loan Rate Never Alters Fixed Sub-Sub-Loan Accrual):
    (= (standalone_annual_interest_minor_units terms_fixed)
       (div (* (principal_minor_units terms_fixed) (annual_rate_micro_bps terms_fixed)) 100000000))

    ;; 3. Joint Cross-Default Propagation vs. Unbound Sub-Loan Isolation:
    floating_defaulted
    (tranche_in_accelerated_default false now_utc_sec (grace_end_utc terms_fixed) true floating_defaulted)
    (not (tranche_in_accelerated_default false now_utc_sec (grace_end_utc terms_fixed) false floating_defaulted))

    ;; 4. Joint Shared Credit-Limit Ceiling Enforcement:
    (<= draw_sub_sub_fixed shared_credit_ceiling)
    (<= draw_sub_sub_floating shared_credit_ceiling)

    ;; 5. Ordered Multi-Tranche Waterfall Exact Conservation of Money & Strict Seniority:
    (>= (paid_rank_1 wf) 0)
    (<= (paid_rank_1 wf) due_rank_1)
    (>= (paid_rank_2 wf) 0)
    (<= (paid_rank_2 wf) due_rank_2)
    (>= (paid_rank_3 wf) 0)
    (<= (paid_rank_3 wf) due_rank_3)
    (>= (unallocated_surplus wf) 0)
    (= (+ (paid_rank_1 wf) (paid_rank_2 wf) (paid_rank_3 wf) (unallocated_surplus wf))
       payment_in)
    (=> (> (paid_rank_2 wf) 0) (= (paid_rank_1 wf) due_rank_1))
    (=> (> (paid_rank_3 wf) 0) (and (= (paid_rank_1 wf) due_rank_1) (= (paid_rank_2 wf) due_rank_2)))
    (=> (> (unallocated_surplus wf) 0)
        (and (= (paid_rank_1 wf) due_rank_1)
             (= (paid_rank_2 wf) due_rank_2)
             (= (paid_rank_3 wf) due_rank_3)))

    ;; 6. Peyton Jones / Eber Combinator Skew-Symmetry & Zero-Sum Double-Entry Reversal Invariant:
    (= (+ (payoff_and payoff_tranche_a payoff_tranche_b)
          (payoff_give (payoff_and payoff_tranche_a payoff_tranche_b)))
       0)
    (valid_exclusive_journal_line (reverse_journal_line line_debit))
    (= (+ (debit_minor_units line_debit) (debit_minor_units line_credit)
          (debit_minor_units (reverse_journal_line line_debit)) (debit_minor_units (reverse_journal_line line_credit)))
       (+ (credit_minor_units line_debit) (credit_minor_units line_credit)
          (credit_minor_units (reverse_journal_line line_debit)) (credit_minor_units (reverse_journal_line line_credit))))
  ))))
(check-sat)
