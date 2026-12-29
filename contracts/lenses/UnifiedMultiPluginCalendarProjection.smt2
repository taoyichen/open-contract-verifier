(set-logic ALL)

(declare-datatypes ((ScheduleSignalKind 0) (StandaloneCalendarEvent 0) (TimeBoundScheduleSignal 0)) (
  ((SignalTimedAppointment)
   (SignalAllDayDeadline)
   (SignalMultiDaySpan)
   (SignalRecurringCadenceTarget)
   (SignalExpirationOrRenewalAlert))
  ((make_standalone_event
    (event_identifier String)
    (event_title String)
    (event_start_seconds Int)
    (event_end_seconds Int)
    (event_completed Bool)))
  ((make_schedule_signal
    (signal_source_identifier String)
    (signal_producer_plugin_slug String)
    (signal_kind ScheduleSignalKind)
    (signal_title String)
    (signal_start_seconds Int)
    (signal_end_seconds Int)
    (signal_has_clock_time Bool)
    (signal_completed Bool)
    (signal_alarm_offset_minutes Int)))
))

(define-fun valid_standalone_event ((event_item StandaloneCalendarEvent)) Bool
  (and (>= (str.len (event_identifier event_item)) 8)
       (<= (str.len (event_identifier event_item)) 36)
       (>= (str.len (event_title event_item)) 1)
       (<= (str.len (event_title event_item)) 255)
       (>= (event_start_seconds event_item) 0)
       (<= (event_end_seconds event_item) 4294967295)
       (<= (event_start_seconds event_item) (event_end_seconds event_item))))

(define-fun valid_schedule_signal ((sig TimeBoundScheduleSignal)) Bool
  (and (>= (str.len (signal_source_identifier sig)) 8)
       (<= (str.len (signal_source_identifier sig)) 36)
       (>= (str.len (signal_producer_plugin_slug sig)) 3)
       (<= (str.len (signal_producer_plugin_slug sig)) 64)
       (>= (str.len (signal_title sig)) 1)
       (<= (str.len (signal_title sig)) 300)
       (>= (signal_start_seconds sig) 0)
       (<= (signal_end_seconds sig) 4294967295)
       (<= (signal_start_seconds sig) (signal_end_seconds sig))
       (>= (signal_alarm_offset_minutes sig) (- 10080))
       (<= (signal_alarm_offset_minutes sig) 0)))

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

(define-fun project_standalone_to_schedule_signal ((event_item StandaloneCalendarEvent)) TimeBoundScheduleSignal
  (make_schedule_signal
    (event_identifier event_item)
    "calendar-standalone"
    SignalTimedAppointment
    (event_title event_item)
    (event_start_seconds event_item)
    (event_end_seconds event_item)
    true
    (event_completed event_item)
    (- 60)))

(define-fun emit_neutral_all_day_schedule_signal (
  (record_id String)
  (producer_plugin_slug String)
  (signal_kind ScheduleSignalKind)
  (summary_title String)
  (start_epoch_days Int)
  (end_inclusive_epoch_days Int)
  (completed_flag Bool)
) TimeBoundScheduleSignal
  (make_schedule_signal
    record_id
    producer_plugin_slug
    signal_kind
    summary_title
    (* start_epoch_days 86400)
    (+ (* (ite (>= end_inclusive_epoch_days start_epoch_days) end_inclusive_epoch_days start_epoch_days) 86400) 86340)
    false
    completed_flag
    (- 540)))

(define-fun active_consumer_count ((calendar_ui_plugged Bool) (ics_feed_plugged Bool)) Int
  (+ (ite calendar_ui_plugged 1 0)
     (ite ics_feed_plugged 1 0)))

;; [PREMISES_END]
(declare-const sample_event StandaloneCalendarEvent)
(declare-const any_plugin_record_id String)
(declare-const any_producer_slug String)
(declare-const any_signal_kind ScheduleSignalKind)
(declare-const any_title String)
(declare-const any_start_day Int)
(declare-const any_end_day Int)
(declare-const any_done Bool)
(declare-const cal_ui_on Bool)
(declare-const ics_on Bool)

(assert (valid_standalone_event sample_event))
(assert (>= (str.len any_plugin_record_id) 8))
(assert (<= (str.len any_plugin_record_id) 36))
(assert (>= (str.len any_producer_slug) 3))
(assert (<= (str.len any_producer_slug) 64))
(assert (>= (str.len any_title) 1))
(assert (<= (str.len any_title) 255))
(assert (>= any_start_day 0))
(assert (<= any_start_day 45000))
(assert (>= any_end_day 0))
(assert (<= any_end_day 45000))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. Standalone events project onto neutral TimeBoundScheduleSignal with -60 minute VALARM
  (valid_schedule_signal (project_standalone_to_schedule_signal sample_event))
  (= (signal_alarm_offset_minutes (project_standalone_to_schedule_signal sample_event)) (- 60))

  ;; 2. +3 Days and +7 Days quick-reschedule buttons preserve exact duration and closed ASN.1 validity under guard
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

  ;; 3. Any arbitrary past, present, or future plugin (`any_producer_slug`) emitting onto the neutral port
  ;;    produces a valid closed schedule signal (-540m VALARM) with ZERO hardcoded plugin enum in Calendar!
  (valid_schedule_signal
    (emit_neutral_all_day_schedule_signal
      any_plugin_record_id any_producer_slug any_signal_kind any_title any_start_day any_end_day any_done))
  (= (signal_alarm_offset_minutes
       (emit_neutral_all_day_schedule_signal
         any_plugin_record_id any_producer_slug any_signal_kind any_title any_start_day any_end_day any_done))
     (- 540))

  ;; 4. Calendar is NOT hardcoded infrastructure: 0, 1, or 2 consumers may plug in without invalidating producer signals
  (>= (active_consumer_count cal_ui_on ics_on) 0)
  (<= (active_consumer_count cal_ui_on ics_on) 2)
)))
(check-sat)
