(set-logic ALL)

(declare-datatypes ((SlotRuntimeState 0) (TowerSupervisorAction 0)) (
  ((SLOT_STOPPED) (SLOT_STAGING_READINESS_CHECK) (SLOT_READY_SERVING) (SLOT_DRAINING_CONNECTIONS))
  ((ACTION_STAGE_INACTIVE) (ACTION_PROMOTE_VERIFIED) (ACTION_COMPLETE_DRAIN) (ACTION_QUARANTINE_FAILED))
))

(define-fun cell_tower_safety_invariant (
  (slot_alpha SlotRuntimeState)
  (slot_beta SlotRuntimeState)
  (layer0_rom_mutated Bool)
  (physical_console_authenticated Bool)
) Bool
  (and
    (or (= slot_alpha SLOT_READY_SERVING) (= slot_beta SLOT_READY_SERVING))
    (=> layer0_rom_mutated physical_console_authenticated)))

(define-fun valid_cell_tower_step (
  (slot_alpha SlotRuntimeState) (slot_beta SlotRuntimeState) (rom_mutated Bool) (console_login Bool)
  (supervisor_action TowerSupervisorAction)
  (next_slot_alpha SlotRuntimeState) (next_slot_beta SlotRuntimeState) (next_rom_mutated Bool)
) Bool
  (and
    (=> (not console_login) (= next_rom_mutated rom_mutated))
    (ite (= supervisor_action ACTION_STAGE_INACTIVE)
      (ite (= slot_alpha SLOT_STOPPED)
        (and (= next_slot_alpha SLOT_STAGING_READINESS_CHECK) (= next_slot_beta slot_beta))
        (ite (= slot_beta SLOT_STOPPED)
          (and (= next_slot_beta SLOT_STAGING_READINESS_CHECK) (= next_slot_alpha slot_alpha))
          (and (= next_slot_alpha slot_alpha) (= next_slot_beta slot_beta))))
    (ite (= supervisor_action ACTION_PROMOTE_VERIFIED)
      (ite (and (= slot_beta SLOT_STAGING_READINESS_CHECK) (= slot_alpha SLOT_READY_SERVING))
        (and (= next_slot_beta SLOT_READY_SERVING) (= next_slot_alpha SLOT_DRAINING_CONNECTIONS))
        (ite (and (= slot_alpha SLOT_STAGING_READINESS_CHECK) (= slot_beta SLOT_READY_SERVING))
          (and (= next_slot_alpha SLOT_READY_SERVING) (= next_slot_beta SLOT_DRAINING_CONNECTIONS))
          (and (= next_slot_alpha slot_alpha) (= next_slot_beta slot_beta))))
    (ite (= supervisor_action ACTION_COMPLETE_DRAIN)
      (ite (and (= slot_alpha SLOT_DRAINING_CONNECTIONS) (= slot_beta SLOT_READY_SERVING))
        (and (= next_slot_alpha SLOT_STOPPED) (= next_slot_beta slot_beta))
        (ite (and (= slot_beta SLOT_DRAINING_CONNECTIONS) (= slot_alpha SLOT_READY_SERVING))
          (and (= next_slot_beta SLOT_STOPPED) (= next_slot_alpha slot_alpha))
          (and (= next_slot_alpha slot_alpha) (= next_slot_beta slot_beta))))
      (ite (= slot_beta SLOT_STAGING_READINESS_CHECK)
        (and (= next_slot_beta SLOT_STOPPED) (= next_slot_alpha slot_alpha))
        (ite (= slot_alpha SLOT_STAGING_READINESS_CHECK)
          (and (= next_slot_alpha SLOT_STOPPED) (= next_slot_beta slot_beta))
          (and (= next_slot_alpha slot_alpha) (= next_slot_beta slot_beta)))))))))

;; [PREMISES_END]
(declare-const current_alpha SlotRuntimeState)
(declare-const current_beta SlotRuntimeState)
(declare-const current_rom Bool)
(declare-const physical_console Bool)
(declare-const step_action TowerSupervisorAction)
(declare-const next_alpha SlotRuntimeState)
(declare-const next_beta SlotRuntimeState)
(declare-const next_rom Bool)

(assert (cell_tower_safety_invariant current_alpha current_beta current_rom physical_console))
(assert (valid_cell_tower_step current_alpha current_beta current_rom physical_console step_action next_alpha next_beta next_rom))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (cell_tower_safety_invariant next_alpha next_beta next_rom physical_console)))
(check-sat)
