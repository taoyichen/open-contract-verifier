(set-logic ALL)

(declare-datatypes ((PersonalNoteVersion1 0) (HierarchicalPersonalNoteVersion2 0)) (
  ((make_note_version_1
    (version_1_identifier String)
    (version_1_title String)
    (version_1_markdown_body String)
    (version_1_pinned Bool)))
  ((make_note_version_2
    (version_2_identifier String)
    (version_2_has_parent Bool)
    (version_2_parent_identifier String)
    (version_2_title String)
    (version_2_markdown_body String)
    (version_2_pinned Bool)))
))

(define-fun valid_note_version_1 ((note_v1 PersonalNoteVersion1)) Bool
  (and (>= (str.len (version_1_identifier note_v1)) 8)
       (<= (str.len (version_1_identifier note_v1)) 36)
       (>= (str.len (version_1_title note_v1)) 1)
       (<= (str.len (version_1_title note_v1)) 200)
       (>= (str.len (version_1_markdown_body note_v1)) 1)
       (<= (str.len (version_1_markdown_body note_v1)) 16384)))

(define-fun valid_note_version_2 ((note_v2 HierarchicalPersonalNoteVersion2)) Bool
  (and (>= (str.len (version_2_identifier note_v2)) 8)
       (<= (str.len (version_2_identifier note_v2)) 36)
       (<= (str.len (version_2_parent_identifier note_v2)) 36)
       (=> (version_2_has_parent note_v2)
           (and (>= (str.len (version_2_parent_identifier note_v2)) 8)
                (not (= (version_2_parent_identifier note_v2) (version_2_identifier note_v2)))))
       (=> (not (version_2_has_parent note_v2))
           (= (str.len (version_2_parent_identifier note_v2)) 0))
       (>= (str.len (version_2_title note_v2)) 1)
       (<= (str.len (version_2_title note_v2)) 200)
       (>= (str.len (version_2_markdown_body note_v2)) 1)
       (<= (str.len (version_2_markdown_body note_v2)) 16384)))

(define-fun lens_upcast_note_v1_to_v2 ((note_v1 PersonalNoteVersion1)) HierarchicalPersonalNoteVersion2
  (make_note_version_2
    (version_1_identifier note_v1)
    false
    ""
    (version_1_title note_v1)
    (version_1_markdown_body note_v1)
    (version_1_pinned note_v1)))

(define-fun lens_get_note_v1 ((stored_v2 HierarchicalPersonalNoteVersion2)) PersonalNoteVersion1
  (make_note_version_1
    (version_2_identifier stored_v2)
    (version_2_title stored_v2)
    (version_2_markdown_body stored_v2)
    (version_2_pinned stored_v2)))

(define-fun lens_put_note_v1 ((stored_v2 HierarchicalPersonalNoteVersion2) (edited_v1 PersonalNoteVersion1)) HierarchicalPersonalNoteVersion2
  (make_note_version_2
    (version_1_identifier edited_v1)
    (ite (= (version_1_identifier edited_v1) (version_2_parent_identifier stored_v2))
         false
         (version_2_has_parent stored_v2))
    (ite (= (version_1_identifier edited_v1) (version_2_parent_identifier stored_v2))
         ""
         (version_2_parent_identifier stored_v2))
    (version_1_title edited_v1)
    (version_1_markdown_body edited_v1)
    (version_1_pinned edited_v1)))

;; [PREMISES_END]
(declare-const stored_note HierarchicalPersonalNoteVersion2)
(declare-const first_note_edit PersonalNoteVersion1)
(declare-const second_note_edit PersonalNoteVersion1)
(assert (valid_note_version_2 stored_note))
(assert (valid_note_version_1 first_note_edit))
(assert (valid_note_version_1 second_note_edit))
(assert (= (version_1_identifier first_note_edit) (version_2_identifier stored_note)))
(assert (= (version_1_identifier second_note_edit) (version_2_identifier stored_note)))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  (= (lens_get_note_v1 (lens_put_note_v1 stored_note first_note_edit)) first_note_edit)
  (= (lens_put_note_v1 stored_note (lens_get_note_v1 stored_note)) stored_note)
  (= (lens_put_note_v1 (lens_put_note_v1 stored_note first_note_edit) second_note_edit)
     (lens_put_note_v1 stored_note second_note_edit))
  (valid_note_version_1 (lens_get_note_v1 stored_note))
  (valid_note_version_2 (lens_upcast_note_v1_to_v2 first_note_edit))
  (valid_note_version_2 (lens_put_note_v1 stored_note first_note_edit))
)))
(check-sat)
