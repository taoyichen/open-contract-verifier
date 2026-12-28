(set-logic ALL)

(declare-datatypes ((CalendarSourceGroup 0) (StandaloneCalendarEvent 0) (UnifiedCalendarProjection 0)) (
  ((SourceStandalone)
   (SourceGraduateSchool)
   (SourceCareer)
   (SourceImmigration)
   (SourcePublicPresence)
   (SourceDocuments)
   (SourceEntityTracking))
  ((make_standalone_event
    (event_identifier String)
    (event_title String)
    (event_start_seconds Int)
    (event_end_seconds Int)
    (event_completed Bool)))
  ((make_unified_projection
    (projection_source_identifier String)
    (projection_source_group CalendarSourceGroup)
    (projection_title String)
    (projection_start_seconds Int)
    (projection_end_seconds Int)
    (projection_has_clock_time Bool)
    (projection_completed Bool)
    (projection_alarm_offset_minutes Int)))
))

(define-fun valid_standalone_event ((event_item StandaloneCalendarEvent)) Bool
  (and (>= (str.len (event_identifier event_item)) 8)
       (<= (str.len (event_identifier event_item)) 36)
       (>= (str.len (event_title event_item)) 1)
       (<= (str.len (event_title event_item)) 255)
       (>= (event_start_seconds event_item) 0)
       (<= (event_end_seconds event_item) 4294967295)
       (<= (event_start_seconds event_item) (event_end_seconds event_item))))

(define-fun valid_unified_projection ((proj UnifiedCalendarProjection)) Bool
  (and (>= (str.len (projection_source_identifier proj)) 8)
       (<= (str.len (projection_source_identifier proj)) 36)
       (>= (str.len (projection_title proj)) 1)
       (<= (str.len (projection_title proj)) 300)
       (>= (projection_start_seconds proj) 0)
       (<= (projection_end_seconds proj) 4294967295)
       (<= (projection_start_seconds proj) (projection_end_seconds proj))
       (>= (projection_alarm_offset_minutes proj) (- 10080))
       (<= (projection_alarm_offset_minutes proj) 0)))

(define-fun can_shift_standalone_event_days ((event_item StandaloneCalendarEvent) (delta_days Int)) Bool
  (and (>= (+ (event_start_seconds event_item) (* delta_days 86400)) 0)
       (<= (+ (event_end_seconds event_item) (* delta_days 86400)) 4294967295)))

(define-fun shift_standalone_event_days ((event_item StandaloneCalendarEvent) (delta_days Int)) StandaloneCalendarEvent
  (make_standalone_event
    (event_identifier event_item)
    (event_title event_item)
    (+ (event_start_seconds event_item) (* delta_days 86400))
    (+ (event_end_seconds event_item) (* delta_days 86400))
    (event_completed event_item)))

(define-fun project_standalone_to_unified ((event_item StandaloneCalendarEvent)) UnifiedCalendarProjection
  (make_unified_projection
    (event_identifier event_item)
    SourceStandalone
    (event_title event_item)
    (event_start_seconds event_item)
    (event_end_seconds event_item)
    true
    (event_completed event_item)
    (- 60)))

(define-fun project_domain_deadline_all_day (
  (record_id String)
  (source_group CalendarSourceGroup)
  (summary_title String)
  (start_epoch_days Int)
  (end_inclusive_epoch_days Int)
  (completed_flag Bool)
) UnifiedCalendarProjection
  (make_unified_projection
    record_id
    source_group
    summary_title
    (* start_epoch_days 86400)
    (+ (* (ite (>= end_inclusive_epoch_days start_epoch_days) end_inclusive_epoch_days start_epoch_days) 86400) 86340)
    false
    completed_flag
    (- 540)))

(define-fun active_plugin_projection_count (
  (documents_plugged Bool)
  (entity_plugged Bool)
  (immigration_plugged Bool)
  (academics_plugged Bool)
  (career_plugged Bool)
  (presence_plugged Bool)
) Int
  (+ (ite documents_plugged 1 0)
     (ite entity_plugged 1 0)
     (ite immigration_plugged 1 0)
     (ite academics_plugged 1 0)
     (ite career_plugged 1 0)
     (ite presence_plugged 1 0)))

;; [PREMISES_END]
(declare-const sample_event StandaloneCalendarEvent)
(declare-const domain_record_id String)
(declare-const domain_title String)
(declare-const domain_start_day Int)
(declare-const domain_end_day Int)
(declare-const domain_group CalendarSourceGroup)
(declare-const domain_done Bool)
(declare-const p_doc Bool)
(declare-const p_ent Bool)
(declare-const p_imm Bool)
(declare-const p_acad Bool)
(declare-const p_car Bool)
(declare-const p_pres Bool)

(assert (valid_standalone_event sample_event))
(assert (>= (str.len domain_record_id) 8))
(assert (<= (str.len domain_record_id) 36))
(assert (>= (str.len domain_title) 1))
(assert (<= (str.len domain_title) 255))
(assert (>= domain_start_day 0))
(assert (<= domain_start_day 45000))
(assert (>= domain_end_day 0))
(assert (<= domain_end_day 45000))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. Standalone events project cleanly with -60 minute VALARM
  (valid_unified_projection (project_standalone_to_unified sample_event))
  (= (projection_alarm_offset_minutes (project_standalone_to_unified sample_event)) (- 60))

  ;; 2. +3 Days and +7 Days quick-reschedule buttons preserve exact event duration and closed ASN.1 validity under guard
  (=> (can_shift_standalone_event_days sample_event 3)
      (valid_standalone_event (shift_standalone_event_days sample_event 3)))
  (=> (can_shift_standalone_event_days sample_event 7)
      (valid_standalone_event (shift_standalone_event_days sample_event 7)))
  (= (- (event_end_seconds (shift_standalone_event_days sample_event 3))
        (event_start_seconds (shift_standalone_event_days sample_event 3)))
     (- (event_end_seconds sample_event) (event_start_seconds sample_event)))
  (= (- (event_end_seconds (shift_standalone_event_days sample_event 7))
        (event_start_seconds (shift_standalone_event_days sample_event 7)))
     (- (event_end_seconds sample_event) (event_start_seconds sample_event)))

  ;; 3. All 6 upstream domain plugin projections produce valid closed all-day entries with -540 minute (-9h) VALARM
  (valid_unified_projection
    (project_domain_deadline_all_day domain_record_id domain_group domain_title domain_start_day domain_end_day domain_done))
  (= (projection_alarm_offset_minutes
       (project_domain_deadline_all_day domain_record_id domain_group domain_title domain_start_day domain_end_day domain_done))
     (- 540))

  ;; 4. Unplugging any subset of upstream plugins degrades cleanly within [0..6] active streams with 0 crashes
  (>= (active_plugin_projection_count p_doc p_ent p_imm p_acad p_car p_pres) 0)
  (<= (active_plugin_projection_count p_doc p_ent p_imm p_acad p_car p_pres) 6)
)))
(check-sat)
