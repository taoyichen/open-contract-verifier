(set-logic ALL)

(declare-datatypes ((ApplicationRecordClosedVersion1 0) (DeadlineProjectionEntryClosedVersion1 0)) (
  ((make_application_record_version_1
    (application_record_identifier String)
    (application_subject_title String)
    (submission_deadline_utc_seconds Int)
    (requires_calendar_alert Bool)))
  ((make_deadline_projection_version_1
    (source_record_identifier String)
    (calendar_summary_title String)
    (deadline_utc_seconds Int)
    (alert_active Bool)))
))

(define-fun valid_application_record_version_1 ((application_record ApplicationRecordClosedVersion1)) Bool
  (and (>= (str.len (application_record_identifier application_record)) 8)
       (<= (str.len (application_record_identifier application_record)) 36)
       (>= (str.len (application_subject_title application_record)) 1)
       (<= (str.len (application_subject_title application_record)) 200)
       (>= (submission_deadline_utc_seconds application_record) 0)
       (<= (submission_deadline_utc_seconds application_record) 4294967295)))

(define-fun valid_deadline_projection_version_1 ((deadline_entry DeadlineProjectionEntryClosedVersion1)) Bool
  (and (>= (str.len (source_record_identifier deadline_entry)) 8)
       (<= (str.len (source_record_identifier deadline_entry)) 36)
       (>= (str.len (calendar_summary_title deadline_entry)) 1)
       (<= (str.len (calendar_summary_title deadline_entry)) 200)
       (>= (deadline_utc_seconds deadline_entry) 0)
       (<= (deadline_utc_seconds deadline_entry) 4294967295)))

(define-fun project_application_to_deadline ((application_record ApplicationRecordClosedVersion1)) DeadlineProjectionEntryClosedVersion1
  (make_deadline_projection_version_1
    (application_record_identifier application_record)
    (application_subject_title application_record)
    (submission_deadline_utc_seconds application_record)
    (requires_calendar_alert application_record)))

;; [PREMISES_END]
(declare-const left_application ApplicationRecordClosedVersion1)
(declare-const right_application ApplicationRecordClosedVersion1)
(assert (valid_application_record_version_1 left_application))
(assert (valid_application_record_version_1 right_application))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  (valid_deadline_projection_version_1 (project_application_to_deadline left_application))
  (=> (= left_application right_application)
      (= (project_application_to_deadline left_application)
         (project_application_to_deadline right_application)))
  (= (source_record_identifier (project_application_to_deadline left_application))
     (application_record_identifier left_application))
  (= (deadline_utc_seconds (project_application_to_deadline left_application))
     (submission_deadline_utc_seconds left_application))
)))
(check-sat)
