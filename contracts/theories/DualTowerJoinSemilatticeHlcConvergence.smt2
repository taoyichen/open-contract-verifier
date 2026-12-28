(set-logic ALL)

(declare-datatypes ((ReplicatedRecordVersion 0)) (
  ((make_replicated_version (hybrid_logical_clock Int) (canonical_der_digest Int)))
))

(define-fun semilattice_join ((left_replica ReplicatedRecordVersion) (right_replica ReplicatedRecordVersion)) ReplicatedRecordVersion
  (ite (> (hybrid_logical_clock left_replica) (hybrid_logical_clock right_replica))
    left_replica
    (ite (< (hybrid_logical_clock left_replica) (hybrid_logical_clock right_replica))
      right_replica
      (ite (>= (canonical_der_digest left_replica) (canonical_der_digest right_replica))
        left_replica
        right_replica))))

;; [PREMISES_END]
(declare-const first_replica ReplicatedRecordVersion)
(declare-const second_replica ReplicatedRecordVersion)
(declare-const third_replica ReplicatedRecordVersion)

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  (= (semilattice_join first_replica second_replica)
     (semilattice_join second_replica first_replica))
  (= (semilattice_join (semilattice_join first_replica second_replica) third_replica)
     (semilattice_join first_replica (semilattice_join second_replica third_replica)))
  (= (semilattice_join first_replica first_replica) first_replica)
)))
(check-sat)
