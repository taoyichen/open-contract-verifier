(set-logic ALL)

(declare-datatypes (
  (ArtifactRelationKind 0)
  (PrivateDomainRecordWithSecretNotes 0)
  (ExportedArtifactDescriptor 0)
  (TypedCrossArtifactLink 0)
  (LinkResolutionOutcome 0)
) (
  ((RelationSupportingDocument)
   (RelationAnnotatedByNote)
   (RelationQualifiesForRule)
   (RelationCitesProofOfWork)
   (RelationRelatedDependency))
  ((make_private_record
    (private_artifact_uri String)
    (private_producer_plugin String)
    (private_category_tag String)
    (private_public_headline String)
    (private_deep_link_route String)
    (private_internal_confidential_notes String)
    (private_internal_numeric_score Int)))
  ((make_artifact_descriptor
    (descriptor_artifact_uri String)
    (descriptor_producer_plugin String)
    (descriptor_category_tag String)
    (descriptor_display_headline String)
    (descriptor_deep_link_route String)))
  ((make_cross_artifact_link
    (link_identifier String)
    (link_subject_uri String)
    (link_object_uri String)
    (link_relation_kind ArtifactRelationKind)))
  ((ResolvedActiveArtifact
    (resolved_headline String)
    (resolved_route String))
   (DormantUnpluggedArtifactHandle
    (dormant_target_uri String)))
))

(define-fun valid_private_record ((rec PrivateDomainRecordWithSecretNotes)) Bool
  (and (>= (str.len (private_artifact_uri rec)) 8)
       (<= (str.len (private_artifact_uri rec)) 160)
       (>= (str.len (private_producer_plugin rec)) 3)
       (<= (str.len (private_producer_plugin rec)) 64)
       (>= (str.len (private_category_tag rec)) 1)
       (<= (str.len (private_category_tag rec)) 64)
       (>= (str.len (private_public_headline rec)) 1)
       (<= (str.len (private_public_headline rec)) 300)
       (>= (str.len (private_deep_link_route rec)) 1)
       (<= (str.len (private_deep_link_route rec)) 255)))

(define-fun valid_artifact_descriptor ((desc ExportedArtifactDescriptor)) Bool
  (and (>= (str.len (descriptor_artifact_uri desc)) 8)
       (<= (str.len (descriptor_artifact_uri desc)) 160)
       (>= (str.len (descriptor_producer_plugin desc)) 3)
       (<= (str.len (descriptor_producer_plugin desc)) 64)
       (>= (str.len (descriptor_category_tag desc)) 1)
       (<= (str.len (descriptor_category_tag desc)) 64)
       (>= (str.len (descriptor_display_headline desc)) 1)
       (<= (str.len (descriptor_display_headline desc)) 300)
       (>= (str.len (descriptor_deep_link_route desc)) 1)
       (<= (str.len (descriptor_deep_link_route desc)) 255)))

(define-fun project_private_record_to_neutral_descriptor ((rec PrivateDomainRecordWithSecretNotes)) ExportedArtifactDescriptor
  (make_artifact_descriptor
    (private_artifact_uri rec)
    (private_producer_plugin rec)
    (private_category_tag rec)
    (private_public_headline rec)
    (private_deep_link_route rec)))

(define-fun valid_cross_artifact_link ((edge TypedCrossArtifactLink)) Bool
  (and (>= (str.len (link_identifier edge)) 8)
       (<= (str.len (link_identifier edge)) 36)
       (>= (str.len (link_subject_uri edge)) 8)
       (<= (str.len (link_subject_uri edge)) 160)
       (>= (str.len (link_object_uri edge)) 8)
       (<= (str.len (link_object_uri edge)) 160)
       (not (= (link_subject_uri edge) (link_object_uri edge)))))

(define-fun resolve_cross_artifact_link (
  (edge TypedCrossArtifactLink)
  (target_producer_plugged_in Bool)
  (emitted_descriptor ExportedArtifactDescriptor)
) LinkResolutionOutcome
  (ite (and target_producer_plugged_in
            (= (link_object_uri edge) (descriptor_artifact_uri emitted_descriptor)))
       (ResolvedActiveArtifact
         (descriptor_display_headline emitted_descriptor)
         (descriptor_deep_link_route emitted_descriptor))
       (DormantUnpluggedArtifactHandle (link_object_uri edge))))

;; [PREMISES_END]
(declare-const rec_alpha PrivateDomainRecordWithSecretNotes)
(declare-const rec_beta PrivateDomainRecordWithSecretNotes)
(declare-const link_edge TypedCrossArtifactLink)

(assert (valid_private_record rec_alpha))
(assert (valid_private_record rec_beta))
(assert (valid_cross_artifact_link link_edge))

;; Suppose rec_alpha and rec_beta have identical public boundary metadata,
;; while their private internal notes and private scores differ arbitrarily!
(assert (= (private_artifact_uri rec_alpha) (private_artifact_uri rec_beta)))
(assert (= (private_producer_plugin rec_alpha) (private_producer_plugin rec_beta)))
(assert (= (private_category_tag rec_alpha) (private_category_tag rec_beta)))
(assert (= (private_public_headline rec_alpha) (private_public_headline rec_beta)))
(assert (= (private_deep_link_route rec_alpha) (private_deep_link_route rec_beta)))
(assert (not (= (private_internal_confidential_notes rec_alpha)
                (private_internal_confidential_notes rec_beta))))
(assert (not (= (private_internal_numeric_score rec_alpha)
                (private_internal_numeric_score rec_beta))))
(assert (= (link_object_uri link_edge) (private_artifact_uri rec_alpha)))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. Closed Validity of Projected Neutral Descriptor
  (valid_artifact_descriptor (project_private_record_to_neutral_descriptor rec_alpha))

  ;; 2. Strict Black-Box Non-Interference (Zero Private-Field Leakage Across Neutral Port):
  ;; Mutating private internal fields cannot alter or leak through the neutral boundary descriptor!
  (= (project_private_record_to_neutral_descriptor rec_alpha)
     (project_private_record_to_neutral_descriptor rec_beta))

  ;; 3. Anti-Self-Loop Invariant on Cross-Artifact Links
  (not (= (link_subject_uri link_edge) (link_object_uri link_edge)))

  ;; 4. Unplug -> Replug Lossless Round-Trip Identity:
  ;; Unplugging target plugin degrades cleanly to DormantUnpluggedArtifactHandle without losing URI,
  ;; and re-plugging restores exact ResolvedActiveArtifact!
  (= (resolve_cross_artifact_link link_edge false (project_private_record_to_neutral_descriptor rec_alpha))
     (DormantUnpluggedArtifactHandle (link_object_uri link_edge)))
  (= (resolve_cross_artifact_link link_edge true (project_private_record_to_neutral_descriptor rec_alpha))
     (ResolvedActiveArtifact (private_public_headline rec_alpha) (private_deep_link_route rec_alpha)))
)))
(check-sat)
