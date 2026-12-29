(set-logic ALL)

(declare-datatypes (
  (ExtendedKeyUsageKind 0)
  (StorageRecordCell 0)
  (IssuedCertificate 0)
) (
  ((EkuServerAuthOnly)
   (EkuClientAuthOnly))
  ((make_storage_cell
    (cell_present Bool)
    (cell_hlc Int)
    (cell_is_tombstone Bool)
    (cell_canonical_der_digest Int)))
  ((make_issued_certificate
    (cert_is_ca Bool)
    (cert_eku ExtendedKeyUsageKind)
    (cert_subject_ipv4 Int)
    (cert_signed_by_offline_root_ca Bool)
    (cert_signed_by_pod_server_only_issuer Bool)))
))

(define-fun valid_storage_cell ((cell StorageRecordCell)) Bool
  (and (>= (cell_hlc cell) 0)
       (<= (cell_hlc cell) 18446744073709551615)
       (>= (cell_canonical_der_digest cell) 0)))

;; Language-agnostic StorageSocketRpcRequestClosed state transition (identical across
;; PostgreSQL 19 socket daemon, standalone C/C++ SQLite 3 WAL socket daemon, and IBM DB2 socket daemon):
(define-fun apply_storage_socket_mutation (
  (existing_cell StorageRecordCell)
  (incoming_hlc Int)
  (incoming_is_tombstone Bool)
  (incoming_der_digest Int)
) StorageRecordCell
  (let ((effective_incoming_digest (ite incoming_is_tombstone 0 incoming_der_digest)))
    (ite (or (not (cell_present existing_cell))
             (> incoming_hlc (cell_hlc existing_cell))
             (and (= incoming_hlc (cell_hlc existing_cell))
                  (or (and incoming_is_tombstone (not (cell_is_tombstone existing_cell)))
                      (and (= incoming_is_tombstone (cell_is_tombstone existing_cell))
                           (< (cell_canonical_der_digest existing_cell) effective_incoming_digest)))))
         (make_storage_cell
           true
           incoming_hlc
           incoming_is_tombstone
           effective_incoming_digest)
         existing_cell)))

;; Constrained Pod Leaf PKI Black Box (`V2_ConstrainedPodLeafPkiDaemon`, pathlen:0, EKU=serverAuth):
;; Zero custom browser CSR signing JS; signs ONLY non-CA serverAuth leaves matching T3's active lease IP!
(define-fun v2_constrained_pod_issuer_allows_certificate (
  (candidate IssuedCertificate)
  (active_lease_ipv4 Int)
) Bool
  (and (cert_signed_by_pod_server_only_issuer candidate)
       (not (cert_signed_by_offline_root_ca candidate))
       (not (cert_is_ca candidate))
       (= (cert_eku candidate) EkuServerAuthOnly)
       (= (cert_subject_ipv4 candidate) active_lease_ipv4)))

;; Cell-Tower Edge Proxy (`T1`) Mutual TLS Client Authentication Gate:
(define-fun t1_tower_accepts_client_mtls_certificate ((presented IssuedCertificate)) Bool
  (and (cert_signed_by_offline_root_ca presented)
       (not (cert_is_ca presented))
       (= (cert_eku presented) EkuClientAuthOnly)))

;; [PREMISES_END]
(declare-const initial_cell StorageRecordCell)
(declare-const hlc_alpha Int)
(declare-const tombstone_alpha Bool)
(declare-const digest_alpha Int)
(declare-const hlc_beta Int)
(declare-const tombstone_beta Bool)
(declare-const digest_beta Int)
(declare-const pod_cert IssuedCertificate)
(declare-const leased_pod_ip Int)

(assert (valid_storage_cell initial_cell))
(assert (>= hlc_alpha 1))
(assert (<= hlc_alpha 18446744073709551615))
(assert (>= digest_alpha 1))
(assert (>= hlc_beta 1))
(assert (<= hlc_beta 18446744073709551615))
(assert (>= digest_beta 1))
(assert (>= leased_pod_ip 1))
(assert (<= leased_pod_ip 4294967295))
(assert (v2_constrained_pod_issuer_allows_certificate pod_cert leased_pod_ip))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  ;; 1. Socket-Isolated Storage Idempotence & Order-Independent Commutativity Across Engines
  ;;    (PostgreSQL 19 socket daemon == C/C++ SQLite 3 WAL socket daemon == IBM DB2 socket daemon):
  (= (apply_storage_socket_mutation
       (apply_storage_socket_mutation initial_cell hlc_alpha tombstone_alpha digest_alpha)
       hlc_alpha tombstone_alpha digest_alpha)
     (apply_storage_socket_mutation initial_cell hlc_alpha tombstone_alpha digest_alpha))

  (= (apply_storage_socket_mutation
       (apply_storage_socket_mutation initial_cell hlc_alpha tombstone_alpha digest_alpha)
       hlc_beta tombstone_beta digest_beta)
     (apply_storage_socket_mutation
       (apply_storage_socket_mutation initial_cell hlc_beta tombstone_beta digest_beta)
       hlc_alpha tombstone_alpha digest_alpha))

  (valid_storage_cell
    (apply_storage_socket_mutation initial_cell hlc_alpha tombstone_alpha digest_alpha))

  ;; 2. Constrained Server-Side Pod Leaf Issuer (`V2`) Non-Forgery Theorem (`0` Browser CSR JS):
  ;;    No certificate ever issued by `V2` can act as a sub-CA OR authenticate as a `clientAuth` user at `T1`!
  (not (cert_is_ca pod_cert))
  (not (t1_tower_accepts_client_mtls_certificate pod_cert))
  (= (cert_subject_ipv4 pod_cert) leased_pod_ip)
)))
(check-sat)
