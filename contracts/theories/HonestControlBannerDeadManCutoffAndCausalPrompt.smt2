(set-logic ALL)

(declare-datatypes ((ControlPlaneBannerState 0) (GlassBoxConversationContext 0)) (
  ((BANNER_VAULT_LOCKED)
   (BANNER_NOT_CONNECTED_TO_REMOTE)
   (BANNER_CONNECTED_GPU_OFF_ZERO_SPEND)
   (BANNER_POD_BOOTING)
   (BANNER_POD_RUNNING_ADDRESS_VISIBLE))
  ((make_glass_box_context
     (context_system_prompt String)
     (context_inlet_filter String)
     (context_charter_markdown String)
     (context_user_message String)
     (context_reasoning_trace String)
     (context_tool_call_arguments String)
     (context_tool_call_output String)
     (context_assistant_prefill String)))
))

(define-fun evaluate_control_banner (
  (passkey_vault_unlocked Bool)
  (remote_provider_authenticated Bool)
  (pod_instance_exists Bool)
  (pod_mutual_tls_verified Bool)
) ControlPlaneBannerState
  (ite (not passkey_vault_unlocked)
    BANNER_VAULT_LOCKED
    (ite (not remote_provider_authenticated)
      BANNER_NOT_CONNECTED_TO_REMOTE
      (ite (not pod_instance_exists)
        BANNER_CONNECTED_GPU_OFF_ZERO_SPEND
        (ite (not pod_mutual_tls_verified)
          BANNER_POD_BOOTING
          BANNER_POD_RUNNING_ADDRESS_VISIBLE)))))

(define-fun effective_hourly_spend_cents (
  (pod_instance_exists Bool)
  (elapsed_runtime_minutes Int)
  (maximum_runtime_minutes Int)
  (continuous_idle_minutes Int)
  (maximum_idle_minutes Int)
  (contracted_rate_cents Int)
) Int
  (ite (or (not pod_instance_exists)
           (>= elapsed_runtime_minutes maximum_runtime_minutes)
           (>= continuous_idle_minutes maximum_idle_minutes))
    0
    contracted_rate_cents))

(define-fun compile_model_prompt_stream ((context GlassBoxConversationContext)) String
  (str.++
    "<SYSTEM>" (context_system_prompt context) "</SYSTEM>"
    "<FILTER>" (context_inlet_filter context) "</FILTER>"
    "<CHARTER>" (context_charter_markdown context) "</CHARTER>"
    "<USER>" (context_user_message context) "</USER>"
    "<THOUGHT>" (context_reasoning_trace context) "</THOUGHT>"
    "<TOOL_INPUT>" (context_tool_call_arguments context) "</TOOL_INPUT>"
    "<TOOL_OUTPUT>" (context_tool_call_output context) "</TOOL_OUTPUT>"
    "<ASSISTANT>" (context_assistant_prefill context)))

;; [PREMISES_END]
(declare-const vault_unlocked Bool)
(declare-const remote_reachable Bool)
(declare-const pod_active Bool)
(declare-const pod_ready Bool)
(declare-const elapsed_minutes Int)
(declare-const maximum_runtime Int)
(declare-const idle_minutes Int)
(declare-const maximum_idle Int)
(declare-const hourly_cents Int)
(declare-const base_context GlassBoxConversationContext)
(declare-const edited_tool_output String)

(assert (> maximum_runtime 0))
(assert (> maximum_idle 0))
(assert (>= hourly_cents 0))
(assert (not (= edited_tool_output (context_tool_call_output base_context))))
(assert (not (str.contains (context_tool_call_output base_context) "</TOOL_OUTPUT>")))
(assert (not (str.contains edited_tool_output "</TOOL_OUTPUT>")))

(define-fun mutated_context () GlassBoxConversationContext
  (make_glass_box_context
    (context_system_prompt base_context)
    (context_inlet_filter base_context)
    (context_charter_markdown base_context)
    (context_user_message base_context)
    (context_reasoning_trace base_context)
    (context_tool_call_arguments base_context)
    edited_tool_output
    (context_assistant_prefill base_context)))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (or
  (and (not remote_reachable) (= (evaluate_control_banner vault_unlocked remote_reachable pod_active pod_ready) BANNER_CONNECTED_GPU_OFF_ZERO_SPEND))
  (and (not vault_unlocked) (= (evaluate_control_banner vault_unlocked remote_reachable pod_active pod_ready) BANNER_CONNECTED_GPU_OFF_ZERO_SPEND))
  (and (or (>= elapsed_minutes maximum_runtime) (>= idle_minutes maximum_idle))
       (> (effective_hourly_spend_cents pod_active elapsed_minutes maximum_runtime idle_minutes maximum_idle hourly_cents) 0))
  (= (compile_model_prompt_stream base_context) (compile_model_prompt_stream mutated_context))
))
(check-sat)
