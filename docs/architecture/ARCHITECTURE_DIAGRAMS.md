# Auto-Generated 2D (Horizontal + Vertical) Multi-Layer (`L0 -> L1 -> V5..V0 -> L2`) Closed-Contract Architecture Atlas

*Deterministically compiled by `open-contract-verifier render-diagrams` from verified `.asn` & 2D topology XML (`0` manual edits, `WCAG 2.2 AA/AAA` screen-reader accessible).*

## 1. `Level 0 / Level 1` — Zoomed-Out Composite Black-Box Constellation

```mermaid
flowchart TB
  L1_ExternalClient["Human & Assistive Client Browser (V5 WCAG 2.2 HTML5 / LiveView over Hardware-Keychain Mutual TLS 1.3; 0 Browser Crypto JS) (1 L2 Black Boxes)"]
  L1_OfflinePki["Air-Gapped Offline Root CA & Post-Quantum Backup Decryption Keystores (V0 Hardware Trust Anchors) (2 L2 Black Boxes)"]
  L1_ExternalAdversary["Untrusted Network & Disqualified Enclosure Crawlers (V1 Edge Link) (1 L2 Black Boxes)"]
  L1_ExternalRunpod["Third-Party GPU Cloud Control API (V4 Compute Lease Provider) (1 L2 Black Boxes)"]
  L1_ExternalInternet["Authorized Git Hosts, SSH Targets, Encrypted Cloud Archive & Public Web (1 L2 Black Boxes)"]
  L1_PeerTower["Peer Cell-Tower Appliance (V1 Dual-Tower Hostile-Network HLC Replica) (1 L2 Black Boxes)"]
  L1_OpenResearchPerimeter["Repo 2: open-research-perimeter (Z3 Deontic Contract & V1 HTTP 451 Feed) (1 L2 Black Boxes)"]
  L1_SecurityAndPkiVault["Isolated V1 Server-Side Encrypted Secret Vault (age/sops) & Constrained pathlen:0 Pod Leaf PKI (step-ca/openssl) (2 L2 Black Boxes)"]
  L1_CellTowerAppliance["Composite Box A: Cell-Tower Appliance (V0 Watchdog + V1 mTLS/HLC + V2 Universal Entity/UTC Waist T5/T8 + V4 Lease Broker + V5 BEAM/Python & Timezone T7) (10 L2 Black Boxes)"]
  L1_PluginEcosystem["Composite Box B: V3 Algebraic Cartridges (ACTUS Waterfalls, Zero-Sum Ledger, Quota/Cascade) & V4 Emergent Workspaces (Entities, Multi-Window Appointments & Alarms) (8 L2 Black Boxes)"]
  L1_SqlStorageSubsystem["Composite Box C: V1 Schema-Blind External Socket Storage Daemons (PostgreSQL 19 / C-C++ SQLite 3 WAL / IBM DB2; 0 C NIFs) (4 L2 Black Boxes)"]
  L1_GlassBoxAgentPod["Composite Box D: Repo 7 unchained-agent-harness (9-Slot Non-Root V1/V4 Glass-Box GPU Agent Pod) (12 L2 Black Boxes)"]
  L1_CellTowerAppliance -->|"ComputeLeaseProvisionPacket (3384.5b)"| L1_ExternalRunpod
  L1_CellTowerAppliance -->|"DualTowerHlcReplicationFrameClosed (264577.0b)"| L1_PeerTower
  L1_CellTowerAppliance -->|"GroceryItemClosedVersion1 (1326.3b) / ClosedDomainRecordV2 (1328.6b) / UniversalEntityNodeClosed (5823.1b) / UniversalMembranePortClosed (3362.6b) / UniversalBitemporalFacetEnvelopeClosed (265776.6b) / EntityWorkspaceProfileFacetClosed (8771.3b) / PersonalNoteClosedVersion1 (132961.0b) / OperatorTimeZonePreferenceClosed (848.5b) / UniversalPortBindingEdgeClosed (6460.6b) / AccrualRuleFacetClosed (1581.3b) / SlidingWindowQuotaSummaryClosed (807.1b) / ContentAndBitmaskStateFacetClosed (143499.0b) / ExportedArtifactDescriptorClosedVersion1 (11832.0b) / BenchmarkRateObservationFacetClosed (2109.0b) / CompositionalContractFacetClosed (2640.7b) / SeparateTrancheTermsFacetClosed (2394.7b) / JointCovenantRuleFacetClosed (34485.0b) / ContractBalanceSnapshotFacetClosed (1739.4b) / CashFlowDecompositionFacetClosed (1823.0b) / InstrumentUnitFacetClosed (2150.3b) / ExactRationalRateFacetClosed (4719.7b) / ConservationAccountFacetClosed (2402.3b) / ZeroSumConservationEntryFacetClosed (9199.5b) / ZeroSumConservationPostingLineFacetClosed (7068.1b) / CalendarOccurrenceFacetClosed (38849.6b) / TimeZoneTransitionRuleClosed (1233.5b) / UniversalUtcWindowQueryClosed (65.0b) / UniversalTimelineMatchProjectionClosed (8053.1b)"| L1_PluginEcosystem
  L1_CellTowerAppliance -->|"VaultReleaseCommandPacket (7.0b)"| L1_SecurityAndPkiVault
  L1_CellTowerAppliance -->|"StorageSocketRpcRequestClosed (264335.4b) / StorageSocketRpcResponseClosed (525166.6b) / DualTowerHlcReplicationFrameClosed (264577.0b)"| L1_SqlStorageSubsystem
  L1_ExternalAdversary -->|"PerimeterCheckPacket (35.6b)"| L1_CellTowerAppliance
  L1_ExternalAdversary -->|"PerimeterCheckPacket (35.6b)"| L1_GlassBoxAgentPod
  L1_ExternalClient -->|"SystemHealthAndOperationsTelemetryClosed (93.6b)"| L1_CellTowerAppliance
  L1_ExternalClient -->|"GlassBoxAgentRpcPacketClosed (131584.0b)"| L1_GlassBoxAgentPod
  L1_ExternalInternet -->|"SlotControlSignalPacket (4.0b)"| L1_CellTowerAppliance
  L1_ExternalRunpod -->|"PodContainerLaunchPacketClosed (52.5b)"| L1_GlassBoxAgentPod
  L1_GlassBoxAgentPod -->|"SinglePodLeaseReleaseWebhookClosed (6.0b)"| L1_CellTowerAppliance
  L1_GlassBoxAgentPod -->|"DirectMtlsWorkloadHydrationClosed (81920.0b) / PostQuantumAgeBackupEnvelope (131104.0b) / GlassBoxAgentRpcPacketClosed (131584.0b)"| L1_ExternalInternet
  L1_GlassBoxAgentPod -->|"PodPublicPkcs10CsrPacket (1056.0b)"| L1_SecurityAndPkiVault
  L1_OpenResearchPerimeter -->|"PerimeterCheckPacket (35.6b)"| L1_CellTowerAppliance
  L1_OpenResearchPerimeter -->|"PerimeterCheckPacket (35.6b)"| L1_GlassBoxAgentPod
  L1_PeerTower -->|"DualTowerHlcReplicationFrameClosed (264577.0b)"| L1_CellTowerAppliance
  L1_PluginEcosystem -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0b) / UniversalUtcTemporalAttachmentClosed (1668.1b)"| L1_CellTowerAppliance
  L1_SecurityAndPkiVault -->|"ComputeLeaseProvisionPacket (3384.5b) / VaultSealedSecretEnvelopeClosed (66786.0b) / PodCsrLeaseIpCheckPacket (33.0b)"| L1_CellTowerAppliance
  L1_SecurityAndPkiVault -->|"DirectMtlsWorkloadHydrationClosed (81920.0b) / SignedCaFalseServerAuthLeafPacket (20.5b)"| L1_GlassBoxAgentPod
  L1_SqlStorageSubsystem -->|"PostQuantumAgeBackupEnvelope (131104.0b)"| L1_ExternalInternet
```

Accessible Vector Diagram: [level1_constellation.svg](level1_constellation.svg)

## 2. `Vertical Dimension (V5 -> V0)` — Six-Layer OS/Networking Abstraction Stack & `V2` Universal Entity/Time Hourglass Waist

```mermaid
flowchart TB
  V5_HumanLocalizationAndWcagPresentation["Layer V5: Human Localization (Beijing/IANA Timezone T7), WCAG 2.2 UI Kernels (Elixir/Phoenix (-) Python) & Accessible Client (4 Nodes · 4 Horizontal Peer Wires)"]
  V4_EmergentDomainAndAgentApplications["Layer V4: Emergent Domain Workspaces (Entities, Unified Calendar/Appointments/Alarms) & 9-Slot Glass-Box Agent Pod (17 Nodes · 21 Horizontal Peer Wires)"]
  V3_CompositionalAlgebraAndRuleCartridges["Layer V3: Compositional Mathematical Algebras (ACTUS + Peyton Jones/Eber Financial Waterfalls, Zero-Sum Ledger, Quota/Cascade Rules) (3 Nodes · 0 Horizontal Peer Wires)"]
  V2_UniversalEntityMembraneAndUtcTimeWaist["Layer V2 (The Narrow Universal Hourglass Waist): Universal Entity, Membrane Port, Hyper-Binding & 0..N Pure-UTC Temporal Attachment Kernel (2 Nodes · 1 Horizontal Peer Wires)"]
  V1_CryptoPerimeterAndByteStorageLink["Layer V1: Mutual TLS 1.3 / HTTP 451 Perimeter, Sealed Vault/PKI & Schema-Blind Byte-Cell Storage Sockets (PostgreSQL 19 / C-C++ SQLite 3 / IBM DB2) (14 Nodes · 16 Horizontal Peer Wires)"]
  V0_ImmutableBootAndSlotSubstrate["Layer V0: Immutable Boot Watchdog (0555 chattr +i), OpenSSH Signed Slot Supervisor & Air-Gapped Hardware Trust Anchors (4 Nodes · 1 Horizontal Peer Wires)"]
  V0_ImmutableBootAndSlotSubstrate -->|"VERTICAL SAP: SlotControlSignalPacket (4.0b)"| V5_HumanLocalizationAndWcagPresentation
  V1_CryptoPerimeterAndByteStorageLink -->|"VERTICAL SAP: VaultSealedSecretEnvelopeClosed (66786.0b) / SynchronizationConflictReviewEntryClosed (150593.0b)"| V2_UniversalEntityMembraneAndUtcTimeWaist
  V1_CryptoPerimeterAndByteStorageLink -->|"VERTICAL SAP: ComputeLeaseProvisionPacket (3384.5b) / PodCsrLeaseIpCheckPacket (33.0b) / DirectMtlsWorkloadHydrationClosed (81920.0b) / PostQuantumAgeBackupEnvelope (131104.0b) / GlassBoxAgentRpcPacketClosed (131584.0b) (+1 more)"| V4_EmergentDomainAndAgentApplications
  V1_CryptoPerimeterAndByteStorageLink -->|"VERTICAL SAP: SystemHealthAndOperationsTelemetryClosed (93.6b)"| V5_HumanLocalizationAndWcagPresentation
  V2_UniversalEntityMembraneAndUtcTimeWaist -->|"VERTICAL SAP: StorageSocketRpcRequestClosed (264335.4b) / StorageSocketRpcResponseClosed (525166.6b)"| V1_CryptoPerimeterAndByteStorageLink
  V2_UniversalEntityMembraneAndUtcTimeWaist -->|"VERTICAL SAP: UniversalEntityNodeClosed (5823.1b) / UniversalPortBindingEdgeClosed (6460.6b) / AccrualRuleFacetClosed (1581.3b) / SlidingWindowQuotaSummaryClosed (807.1b) / ContentAndBitmaskStateFacetClosed (143499.0b) (+12 more)"| V3_CompositionalAlgebraAndRuleCartridges
  V2_UniversalEntityMembraneAndUtcTimeWaist -->|"VERTICAL SAP: GroceryItemClosedVersion1 (1326.3b) / ClosedDomainRecordV2 (1328.6b) / UniversalEntityNodeClosed (5823.1b) / UniversalMembranePortClosed (3362.6b) / UniversalBitemporalFacetEnvelopeClosed (265776.6b) (+5 more)"| V4_EmergentDomainAndAgentApplications
  V3_CompositionalAlgebraAndRuleCartridges -->|"VERTICAL SAP: ExportedArtifactDescriptorClosedVersion1 (11832.0b) / UniversalUtcTemporalAttachmentClosed (1668.1b)"| V2_UniversalEntityMembraneAndUtcTimeWaist
  V4_EmergentDomainAndAgentApplications -->|"VERTICAL SAP: SlotControlSignalPacket (4.0b)"| V0_ImmutableBootAndSlotSubstrate
  V4_EmergentDomainAndAgentApplications -->|"VERTICAL SAP: GlassBoxAgentRpcPacketClosed (131584.0b) / SlotControlSignalPacket (4.0b)"| V1_CryptoPerimeterAndByteStorageLink
  V4_EmergentDomainAndAgentApplications -->|"VERTICAL SAP: ExportedArtifactDescriptorClosedVersion1 (11832.0b) / UniversalUtcTemporalAttachmentClosed (1668.1b)"| V2_UniversalEntityMembraneAndUtcTimeWaist
  V4_EmergentDomainAndAgentApplications -->|"VERTICAL SAP: ComputeLeaseScalarTelemetryClosed (66.8b) / EmergencyPodWindDownReportClosed (28.0b)"| V5_HumanLocalizationAndWcagPresentation
  V5_HumanLocalizationAndWcagPresentation -->|"VERTICAL SAP: SystemHealthAndOperationsTelemetryClosed (93.6b) / GlassBoxAgentRpcPacketClosed (131584.0b) / VaultReleaseCommandPacket (7.0b) / DualTowerHlcReplicationFrameClosed (264577.0b)"| V1_CryptoPerimeterAndByteStorageLink
  V5_HumanLocalizationAndWcagPresentation -->|"VERTICAL SAP: UniversalEntityNodeClosed (5823.1b) / WorkspaceSystemConfigurationClosed (802.0b) / ExtendedPodLoadingParametersClosed (80514.2b) / ExportedArtifactDescriptorClosedVersion1 (11832.0b) / UniversalUtcWindowQueryClosed (65.0b) (+1 more)"| V2_UniversalEntityMembraneAndUtcTimeWaist
  V5_HumanLocalizationAndWcagPresentation -->|"VERTICAL SAP: OperatorTimeZonePreferenceClosed (848.5b) / TimeZoneTransitionRuleClosed (1233.5b)"| V4_EmergentDomainAndAgentApplications
```

Accessible Vector Diagram: [level1_vertical_abstraction_stack.svg](level1_vertical_abstraction_stack.svg)

## 3. `Level 2` Zoom-In #1 — Inside `unchained-agent-harness` (Fixed 9-Slot Non-Root UID 1000 Glass-Box GPU Agent Pod)

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: unchained-agent-harness (Fixed 9-Slot Non-Root UID 1000 Glass-Box GPU Agent Pod)"]
    P1_PodCsrAndRamTlsKeygen["P1: V1 Ephemeral RAM ECDSA P-256 TLS Keygen & Public PKCS#10 CSR Emitter"]
    P2_PodMutualTlsAndHttp451Nginx["P2: V1 Pod Mutual TLS 1.3 (:8443 444 Raw Drop) & HTTP 451 Edge Proxy"]
    P3_DirectMtlsWorkloadSecretBroker["P3: V1 Direct Mutual TLS RAM Secret Broker (/dev/shm 0600 ssh-agent & Host-Pinned Proxy)"]
    P4_ZeroPrivLeaseMonitorAndExitSync["P4: V4 Zero-Privilege Lease Monitor & Encrypted Exit Sync (0 Cloud Billing Keys)"]
    P5A_GlassBoxUi_OpenWebUI["P5A: V4 Open WebUI Glass-Box Causal Context Editor (:3000 provider=llama.cpp)"]
    P5B_AltAgentHarness_Headless["P5B: V4 Swappable Alternative Headless / CLI OpenAI-Compatible Agent Harness"]
    P6A_InferenceAlu_LlamaServer["P6A: V4 llama-server CUDA Inference Engine (:8080 256K Native / 512K YaRN)"]
    P6B_InferenceAlu_vLLM["P6B: V4 Swappable vLLM / SGLang CUDA Inference Engine (:8080)"]
    P7_WorkspaceSandbox_OpenTerminal["P7: V4 Open-Terminal Workspace Sandbox (:8001 git, openpyxl, ssh/scp, apt-get/uv)"]
    P8_DynamicMcpBus_Mcpo["P8: V4 Dynamic Private MCP-to-OpenAPI Bus (:8002 mcpo --hot-reload, 0 Edges to P9)"]
    P9A_WebSearch_Ddgs["P9A: V4 Disjoint Public Web Grounding (ddgs Zero-Key Search + mcp-server-fetch)"]
    P9B_WebSearch_Searxng["P9B: V4 Swappable Alternative SearXNG Public Web Search Engine"]
  end
  EXT_ClientBrowser_MutualTlsUi["External Boundary: Standard Accessible Browser over Hardware-Keychain Mutual TLS 1.3 (V5 WCAG 2.2 Presentation; 0 Browser Crypto JS)"]
  EXT_ExcludedCrawler_Anthropic["External Boundary: Disqualified Enclosure Crawler / AS399358 Adversary"]
  EXT_Git_Ssh_CloudDrive_Web["External Boundary: External Git Hosts, SSH Servers, Encrypted Cloud Backup & Public Web"]
  EXT_RunpodCloudApi["External Boundary: GPU Cloud Provider Control Plane API"]
  R1_LegalRuleMlAndOverlayFeed["External Boundary: R1: Verified Deontic Legal & Banned-Entity HTTP 451 Rule Feed"]
  T3_ComputeLeaseBroker_RamOnly["External Boundary: T3: Isolated RAM-Only Compute Lease & Emergency Wind-Down Broker (0 SQL Edges, 0 Plugin Edges)"]
  V1_EncryptedSecretVaultDaemon["External Boundary: V1: Socket-Isolated Encrypted Secret Vault Daemon (age/sops Sealed At Rest; Scoped Socket Release)"]
  V2_ConstrainedPodLeafPkiDaemon["External Boundary: V2: Socket-Isolated Constrained Pod Leaf PKI Daemon (step-ca/openssl pathlen:0 EKU=serverAuth Only)"]
  R1_LegalRuleMlAndOverlayFeed -->|"PerimeterCheckPacket (35.6 bits)"| P2_PodMutualTlsAndHttp451Nginx
  EXT_ExcludedCrawler_Anthropic <-->|"PerimeterCheckPacket (35.6 bits)"| P2_PodMutualTlsAndHttp451Nginx
  EXT_ClientBrowser_MutualTlsUi <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P2_PodMutualTlsAndHttp451Nginx
  V1_EncryptedSecretVaultDaemon <-->|"DirectMtlsWorkloadHydrationClosed (81920.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P1_PodCsrAndRamTlsKeygen -->|"PodPublicPkcs10CsrPacket (1056.0 bits)"| V2_ConstrainedPodLeafPkiDaemon
  V2_ConstrainedPodLeafPkiDaemon -->|"SignedCaFalseServerAuthLeafPacket (20.5 bits)"| P1_PodCsrAndRamTlsKeygen
  P1_PodCsrAndRamTlsKeygen -->|"SignedCaFalseServerAuthLeafPacket (20.5 bits)"| P2_PodMutualTlsAndHttp451Nginx
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (52.5 bits)"| P4_ZeroPrivLeaseMonitorAndExitSync
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SinglePodLeaseReleaseWebhookClosed (6.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  P7_WorkspaceSandbox_OpenTerminal <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P8_DynamicMcpBus_Mcpo <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SlotControlSignalPacket (4.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P3_DirectMtlsWorkloadSecretBroker -->|"DirectMtlsWorkloadHydrationClosed (81920.0 bits)"| EXT_Git_Ssh_CloudDrive_Web
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| EXT_Git_Ssh_CloudDrive_Web
  P7_WorkspaceSandbox_OpenTerminal -->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| EXT_Git_Ssh_CloudDrive_Web
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (52.5 bits)"| P6A_InferenceAlu_LlamaServer
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (52.5 bits)"| P6B_InferenceAlu_vLLM
  P2_PodMutualTlsAndHttp451Nginx <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P5A_GlassBoxUi_OpenWebUI
  P2_PodMutualTlsAndHttp451Nginx <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P5B_AltAgentHarness_Headless
  P2_PodMutualTlsAndHttp451Nginx <-->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P6A_InferenceAlu_LlamaServer
  P2_PodMutualTlsAndHttp451Nginx <-->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P6B_InferenceAlu_vLLM
  P5A_GlassBoxUi_OpenWebUI -->|"SlotControlSignalPacket (4.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P5B_AltAgentHarness_Headless -->|"SlotControlSignalPacket (4.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P7_WorkspaceSandbox_OpenTerminal
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P7_WorkspaceSandbox_OpenTerminal
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P8_DynamicMcpBus_Mcpo
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P8_DynamicMcpBus_Mcpo
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6A_InferenceAlu_LlamaServer
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6B_InferenceAlu_vLLM
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6A_InferenceAlu_LlamaServer
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P6B_InferenceAlu_vLLM
  P6A_InferenceAlu_LlamaServer -->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P4_ZeroPrivLeaseMonitorAndExitSync
  P6B_InferenceAlu_vLLM -->|"InferenceSlotsScalarTelemetryClosed (42.4 bits)"| P4_ZeroPrivLeaseMonitorAndExitSync
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9A_WebSearch_Ddgs
  P5A_GlassBoxUi_OpenWebUI <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9B_WebSearch_Searxng
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9A_WebSearch_Ddgs
  P5B_AltAgentHarness_Headless <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P9B_WebSearch_Searxng
```

Accessible Vector Diagram: [level2_glass_box_agent_pod.svg](level2_glass_box_agent_pod.svg)

## 4. `Level 2` Zoom-In #2 — Inside Cell-Tower Appliance, `V2` Universal Waist, `V3/V4` Cartridges & `V1` External Socket Storage

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: Cell-Tower Appliance (Elixir/Phoenix BEAM and Python), 8 Zero-DDL Pure-Contract Cartridges & External Socket Storage"]
    G1_HierarchicalEntitiesAndTemporalStates["G1: V4 Emergent Entity Workspace (/entities/ — People, Orgs, Labs, IDs, Notes, Drive Pointers & Courses Over V2 Universal Entities)"]
    G2_MembraneRelationshipsAndSubcontracts["G2: V3 Quota, Freshness-Cascade & Bitmask Completion Algebra (/relationships/ — Over V2 Port Bindings & UTC Attachments)"]
    G3_HierarchicalFinancialContracts["G3: V3 Compositional ACTUS + Peyton Jones/Eber Financial & Waterfall Algebra (/financial-contracts/ — Sub-Loans & Covenants Over V2 Entities)"]
    G4_ZeroSumMultiCurrencyLedger["G4: V3 Zero-Sum Multi-Currency Conservation & Exact Rational FX Algebra (/ledger/ — Over V2 Account & Entry Entities)"]
    G5_PureUtcCalendarAndSeriesView["G5: V4 Emergent Alarms (1 Timestamp), Appointments ([start,end]), Multi-Window Events & Unified Month View (/calendar/)"]
    K1_Tier1DeclarativePlugin_V1["K1: V4 Tier-1 Declarative Grocery Cartridge (0 MB RAM, Version 1 via V2 Bidirectional Lens)"]
    K2_Tier2PolyglotSocketPlugin_V2["K2: V4 Tier-2 Sandboxed Polyglot Unix-Socket Grocery Cartridge (ASN.1 DER + 5s Circuit Breaker)"]
    K3_DormantCollectionVaultViewer["K3: V4 Dormant Closed-Record Collection Vault (/data/ Always-On Zero-Plugin Fallback & CSV/JSON Exporter)"]
    S1A_StorageSocketDaemon_PostgreSQL19["S1A: V1 External PostgreSQL 19 Byte-Cell Socket Storage Daemon (ASN.1 DER Socket; 0 Domain Schema Coupling)"]
    S1B_StorageSocketDaemon_SQLite3Wal["S1B: V1 External Standalone C/C++ SQLite 3 WAL Byte-Cell Socket Storage Daemon (0 BEAM C NIFs)"]
    S1C_StorageSocketDaemon_IbmDb2["S1C: V1 External IBM Mainframe DB2 Byte-Cell Socket Storage Daemon (ASN.1 DER Socket)"]
    S3_PostQuantumAgeBackupDiode["S3: V1 Post-Quantum Encrypted Backup Diode (zstd + age ML-KEM-768 + X25519)"]
    T0_Layer0ImmutableWatchdog["T0: Layer-0 Immutable Boot Watchdog (0555 chattr +i / chflags uchg)"]
    T1_MutualTlsAndHttp451Nginx["T1: Static Mutual TLS 1.3 & HTTP 451 Edge Router (:443 -) :8000/:8001)"]
    T2_Layer1SignedSlotUpgrader["T2: Layer-1 Unprivileged OpenSSH Commit-Verified Blue/Green Slot Upgrader"]
    T3_ComputeLeaseBroker_RamOnly["T3: Isolated RAM-Only Compute Lease & Emergency Wind-Down Broker (0 SQL Edges, 0 Plugin Edges)"]
    T4A_OperationalKernel_BEAM["T4A: Operational UI Kernel Slot A (V5 Elixir + Phoenix LiveView + Bandit + OTP :asn1; 0 C NIFs)"]
    T4B_OperationalKernel_Python["T4B: Operational UI Kernel Slot B (V5 Python FastAPI/Uvicorn + asn1tools; 0 Baked-In DB)"]
    T5_ClosedContractDataBrokerAndLenses["T5: V2 Universal Entity, Membrane-Port, Hyper-Binding, Bitemporal Facet & Version-Lens Kernel (Hourglass Waist)"]
    T6_DualTowerHlcSyncEngine["T6: V1 Schema-Blind Dual-Tower HLC Join-Semilattice Replication Engine (ASN.1 UPER)"]
    T7_TimeZoneTranslationAuthority["T7: V5 Presentation-Only IANA Timezone Table & Active Operator Timezone (Beijing UTC+8 (-) V2 Pure UTC; 0 Bleed Into V0..V3)"]
    T8_PureUtcTimelineIndex["T8: V2 Universal 0..N Pure-UTC Temporal Attachment Index (1-Timestamp Alarms, [start,end] Appointments & Multi-Window Events)"]
  end
  EXT_ClientBrowser_MutualTlsUi["External Boundary: Standard Accessible Browser over Hardware-Keychain Mutual TLS 1.3 (V5 WCAG 2.2 Presentation; 0 Browser Crypto JS)"]
  EXT_ExcludedCrawler_Anthropic["External Boundary: Disqualified Enclosure Crawler / AS399358 Adversary"]
  EXT_Git_Ssh_CloudDrive_Web["External Boundary: External Git Hosts, SSH Servers, Encrypted Cloud Backup & Public Web"]
  EXT_PeerCellTower["External Boundary: Peer Cell-Tower Appliance (V1 Schema-Blind Bidirectional HLC Replica)"]
  EXT_RunpodCloudApi["External Boundary: GPU Cloud Provider Control Plane API"]
  P4_ZeroPrivLeaseMonitorAndExitSync["External Boundary: P4: V4 Zero-Privilege Lease Monitor & Encrypted Exit Sync (0 Cloud Billing Keys)"]
  R1_LegalRuleMlAndOverlayFeed["External Boundary: R1: Verified Deontic Legal & Banned-Entity HTTP 451 Rule Feed"]
  V1_EncryptedSecretVaultDaemon["External Boundary: V1: Socket-Isolated Encrypted Secret Vault Daemon (age/sops Sealed At Rest; Scoped Socket Release)"]
  V2_ConstrainedPodLeafPkiDaemon["External Boundary: V2: Socket-Isolated Constrained Pod Leaf PKI Daemon (step-ca/openssl pathlen:0 EKU=serverAuth Only)"]
  R1_LegalRuleMlAndOverlayFeed -->|"PerimeterCheckPacket (35.6 bits)"| T1_MutualTlsAndHttp451Nginx
  EXT_ExcludedCrawler_Anthropic <-->|"PerimeterCheckPacket (35.6 bits)"| T1_MutualTlsAndHttp451Nginx
  T0_Layer0ImmutableWatchdog -->|"SlotControlSignalPacket (4.0 bits)"| T2_Layer1SignedSlotUpgrader
  EXT_Git_Ssh_CloudDrive_Web -->|"SlotControlSignalPacket (4.0 bits)"| T2_Layer1SignedSlotUpgrader
  EXT_ClientBrowser_MutualTlsUi <-->|"SystemHealthAndOperationsTelemetryClosed (93.6 bits)"| T1_MutualTlsAndHttp451Nginx
  T4A_OperationalKernel_BEAM <-->|"VaultReleaseCommandPacket (7.0 bits)"| V1_EncryptedSecretVaultDaemon
  T4B_OperationalKernel_Python <-->|"VaultReleaseCommandPacket (7.0 bits)"| V1_EncryptedSecretVaultDaemon
  V1_EncryptedSecretVaultDaemon <-->|"ComputeLeaseProvisionPacket (3384.5 bits)"| T3_ComputeLeaseBroker_RamOnly
  T3_ComputeLeaseBroker_RamOnly <-->|"ComputeLeaseProvisionPacket (3384.5 bits)"| EXT_RunpodCloudApi
  V1_EncryptedSecretVaultDaemon -->|"VaultSealedSecretEnvelopeClosed (66786.0 bits) [Sealed:ServerAtRestVaultKey]"| T5_ClosedContractDataBrokerAndLenses
  V2_ConstrainedPodLeafPkiDaemon <-->|"PodCsrLeaseIpCheckPacket (33.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SinglePodLeaseReleaseWebhookClosed (6.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  S3_PostQuantumAgeBackupDiode -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| EXT_Git_Ssh_CloudDrive_Web
  T6_DualTowerHlcSyncEngine -->|"DualTowerHlcReplicationFrameClosed (264577.0 bits) [Sealed:ServerAtRestVaultKey]"| EXT_PeerCellTower
  EXT_PeerCellTower -->|"DualTowerHlcReplicationFrameClosed (264577.0 bits) [Sealed:ServerAtRestVaultKey]"| T6_DualTowerHlcSyncEngine
  T1_MutualTlsAndHttp451Nginx <-->|"SystemHealthAndOperationsTelemetryClosed (93.6 bits)"| T4A_OperationalKernel_BEAM
  T1_MutualTlsAndHttp451Nginx <-->|"SystemHealthAndOperationsTelemetryClosed (93.6 bits)"| T4B_OperationalKernel_Python
  T2_Layer1SignedSlotUpgrader -->|"SlotControlSignalPacket (4.0 bits)"| T4A_OperationalKernel_BEAM
  T2_Layer1SignedSlotUpgrader -->|"SlotControlSignalPacket (4.0 bits)"| T4B_OperationalKernel_Python
  T3_ComputeLeaseBroker_RamOnly -->|"ComputeLeaseScalarTelemetryClosed (66.8 bits)"| T4A_OperationalKernel_BEAM
  T3_ComputeLeaseBroker_RamOnly -->|"ComputeLeaseScalarTelemetryClosed (66.8 bits)"| T4B_OperationalKernel_Python
  T3_ComputeLeaseBroker_RamOnly -->|"EmergencyPodWindDownReportClosed (28.0 bits)"| T4A_OperationalKernel_BEAM
  T3_ComputeLeaseBroker_RamOnly -->|"EmergencyPodWindDownReportClosed (28.0 bits)"| T4B_OperationalKernel_Python
  T4A_OperationalKernel_BEAM <-->|"UniversalEntityNodeClosed (5823.1 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"UniversalEntityNodeClosed (5823.1 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"WorkspaceSystemConfigurationClosed (802.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"WorkspaceSystemConfigurationClosed (802.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"ExtendedPodLoadingParametersClosed (80514.2 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"ExtendedPodLoadingParametersClosed (80514.2 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM -->|"DualTowerHlcReplicationFrameClosed (264577.0 bits) [Sealed:ServerAtRestVaultKey]"| T6_DualTowerHlcSyncEngine
  T4B_OperationalKernel_Python -->|"DualTowerHlcReplicationFrameClosed (264577.0 bits) [Sealed:ServerAtRestVaultKey]"| T6_DualTowerHlcSyncEngine
  T6_DualTowerHlcSyncEngine -->|"SynchronizationConflictReviewEntryClosed (150593.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"OperatorTimeZonePreferenceClosed (848.5 bits)"| T7_TimeZoneTranslationAuthority
  T4B_OperationalKernel_Python <-->|"OperatorTimeZonePreferenceClosed (848.5 bits)"| T7_TimeZoneTranslationAuthority
  T4A_OperationalKernel_BEAM <-->|"TimeZoneTransitionRuleClosed (1233.5 bits)"| T7_TimeZoneTranslationAuthority
  T4B_OperationalKernel_Python <-->|"TimeZoneTransitionRuleClosed (1233.5 bits)"| T7_TimeZoneTranslationAuthority
  T4A_OperationalKernel_BEAM <-->|"UniversalUtcWindowQueryClosed (65.0 bits)"| T8_PureUtcTimelineIndex
  T4B_OperationalKernel_Python <-->|"UniversalUtcWindowQueryClosed (65.0 bits)"| T8_PureUtcTimelineIndex
  T4A_OperationalKernel_BEAM <-->|"UniversalTimelineMatchProjectionClosed (8053.1 bits)"| T8_PureUtcTimelineIndex
  T4B_OperationalKernel_Python <-->|"UniversalTimelineMatchProjectionClosed (8053.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcRequestClosed (264335.4 bits) [Sealed:ServerAtRestVaultKey]"| S1A_StorageSocketDaemon_PostgreSQL19
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcRequestClosed (264335.4 bits) [Sealed:ServerAtRestVaultKey]"| S1B_StorageSocketDaemon_SQLite3Wal
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcRequestClosed (264335.4 bits) [Sealed:ServerAtRestVaultKey]"| S1C_StorageSocketDaemon_IbmDb2
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcResponseClosed (525166.6 bits) [Sealed:ServerAtRestVaultKey]"| S1A_StorageSocketDaemon_PostgreSQL19
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcResponseClosed (525166.6 bits) [Sealed:ServerAtRestVaultKey]"| S1B_StorageSocketDaemon_SQLite3Wal
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcResponseClosed (525166.6 bits) [Sealed:ServerAtRestVaultKey]"| S1C_StorageSocketDaemon_IbmDb2
  T6_DualTowerHlcSyncEngine <-->|"DualTowerHlcReplicationFrameClosed (264577.0 bits) [Sealed:ServerAtRestVaultKey]"| S1A_StorageSocketDaemon_PostgreSQL19
  T6_DualTowerHlcSyncEngine <-->|"DualTowerHlcReplicationFrameClosed (264577.0 bits) [Sealed:ServerAtRestVaultKey]"| S1B_StorageSocketDaemon_SQLite3Wal
  T6_DualTowerHlcSyncEngine <-->|"DualTowerHlcReplicationFrameClosed (264577.0 bits) [Sealed:ServerAtRestVaultKey]"| S1C_StorageSocketDaemon_IbmDb2
  S1A_StorageSocketDaemon_PostgreSQL19 -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  S1B_StorageSocketDaemon_SQLite3Wal -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  S1C_StorageSocketDaemon_IbmDb2 -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  T5_ClosedContractDataBrokerAndLenses <-->|"GroceryItemClosedVersion1 (1326.3 bits)"| K1_Tier1DeclarativePlugin_V1
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K2_Tier2PolyglotSocketPlugin_V2
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K3_DormantCollectionVaultViewer
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalMembranePortClosed (3362.6 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalBitemporalFacetEnvelopeClosed (265776.6 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"EntityWorkspaceProfileFacetClosed (8771.3 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"PersonalNoteClosedVersion1 (132961.0 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T7_TimeZoneTranslationAuthority -->|"OperatorTimeZonePreferenceClosed (848.5 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  G1_HierarchicalEntitiesAndTemporalStates -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G1_HierarchicalEntitiesAndTemporalStates -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalPortBindingEdgeClosed (6460.6 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"AccrualRuleFacetClosed (1581.3 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"SlidingWindowQuotaSummaryClosed (807.1 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ContentAndBitmaskStateFacetClosed (143499.0 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| G2_MembraneRelationshipsAndSubcontracts
  G2_MembraneRelationshipsAndSubcontracts -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G2_MembraneRelationshipsAndSubcontracts -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalPortBindingEdgeClosed (6460.6 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"BenchmarkRateObservationFacetClosed (2109.0 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"CompositionalContractFacetClosed (2640.7 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"SeparateTrancheTermsFacetClosed (2394.7 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"JointCovenantRuleFacetClosed (34485.0 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ContractBalanceSnapshotFacetClosed (1739.4 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"CashFlowDecompositionFacetClosed (1823.0 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| G3_HierarchicalFinancialContracts
  G3_HierarchicalFinancialContracts -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G3_HierarchicalFinancialContracts -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"InstrumentUnitFacetClosed (2150.3 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ExactRationalRateFacetClosed (4719.7 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ConservationAccountFacetClosed (2402.3 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ZeroSumConservationEntryFacetClosed (9199.5 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ZeroSumConservationPostingLineFacetClosed (7068.1 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| G4_ZeroSumMultiCurrencyLedger
  G4_ZeroSumMultiCurrencyLedger -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G4_ZeroSumMultiCurrencyLedger -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G5_PureUtcCalendarAndSeriesView
  T5_ClosedContractDataBrokerAndLenses <-->|"CalendarOccurrenceFacetClosed (38849.6 bits)"| G5_PureUtcCalendarAndSeriesView
  T7_TimeZoneTranslationAuthority -->|"OperatorTimeZonePreferenceClosed (848.5 bits)"| G5_PureUtcCalendarAndSeriesView
  T7_TimeZoneTranslationAuthority -->|"TimeZoneTransitionRuleClosed (1233.5 bits)"| G5_PureUtcCalendarAndSeriesView
  G5_PureUtcCalendarAndSeriesView -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T8_PureUtcTimelineIndex <-->|"UniversalUtcWindowQueryClosed (65.0 bits)"| G5_PureUtcCalendarAndSeriesView
  T8_PureUtcTimelineIndex <-->|"UniversalTimelineMatchProjectionClosed (8053.1 bits)"| G5_PureUtcCalendarAndSeriesView
```

Accessible Vector Diagram: [level2_cell_tower_plugins_storage.svg](level2_cell_tower_plugins_storage.svg)

## 5. `Level 2` Zoom-In #3 — Complete 8-Node `V3/V4` Cartridge Ecosystem Over `V2` Universal Waist

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: Complete 8-Node Pure-Contract Cartridge Ecosystem & V2 Universal Waist Projections"]
    G1_HierarchicalEntitiesAndTemporalStates["G1: V4 Emergent Entity Workspace (/entities/ — People, Orgs, Labs, IDs, Notes, Drive Pointers & Courses Over V2 Universal Entities)"]
    G2_MembraneRelationshipsAndSubcontracts["G2: V3 Quota, Freshness-Cascade & Bitmask Completion Algebra (/relationships/ — Over V2 Port Bindings & UTC Attachments)"]
    G3_HierarchicalFinancialContracts["G3: V3 Compositional ACTUS + Peyton Jones/Eber Financial & Waterfall Algebra (/financial-contracts/ — Sub-Loans & Covenants Over V2 Entities)"]
    G4_ZeroSumMultiCurrencyLedger["G4: V3 Zero-Sum Multi-Currency Conservation & Exact Rational FX Algebra (/ledger/ — Over V2 Account & Entry Entities)"]
    G5_PureUtcCalendarAndSeriesView["G5: V4 Emergent Alarms (1 Timestamp), Appointments ([start,end]), Multi-Window Events & Unified Month View (/calendar/)"]
    K1_Tier1DeclarativePlugin_V1["K1: V4 Tier-1 Declarative Grocery Cartridge (0 MB RAM, Version 1 via V2 Bidirectional Lens)"]
    K2_Tier2PolyglotSocketPlugin_V2["K2: V4 Tier-2 Sandboxed Polyglot Unix-Socket Grocery Cartridge (ASN.1 DER + 5s Circuit Breaker)"]
    K3_DormantCollectionVaultViewer["K3: V4 Dormant Closed-Record Collection Vault (/data/ Always-On Zero-Plugin Fallback & CSV/JSON Exporter)"]
  end
  T5_ClosedContractDataBrokerAndLenses["External Boundary: T5: V2 Universal Entity, Membrane-Port, Hyper-Binding, Bitemporal Facet & Version-Lens Kernel (Hourglass Waist)"]
  T7_TimeZoneTranslationAuthority["External Boundary: T7: V5 Presentation-Only IANA Timezone Table & Active Operator Timezone (Beijing UTC+8 (-) V2 Pure UTC; 0 Bleed Into V0..V3)"]
  T8_PureUtcTimelineIndex["External Boundary: T8: V2 Universal 0..N Pure-UTC Temporal Attachment Index (1-Timestamp Alarms, [start,end] Appointments & Multi-Window Events)"]
  T5_ClosedContractDataBrokerAndLenses <-->|"GroceryItemClosedVersion1 (1326.3 bits)"| K1_Tier1DeclarativePlugin_V1
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K2_Tier2PolyglotSocketPlugin_V2
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K3_DormantCollectionVaultViewer
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalMembranePortClosed (3362.6 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalBitemporalFacetEnvelopeClosed (265776.6 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"EntityWorkspaceProfileFacetClosed (8771.3 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T5_ClosedContractDataBrokerAndLenses <-->|"PersonalNoteClosedVersion1 (132961.0 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  T7_TimeZoneTranslationAuthority -->|"OperatorTimeZonePreferenceClosed (848.5 bits)"| G1_HierarchicalEntitiesAndTemporalStates
  G1_HierarchicalEntitiesAndTemporalStates -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G1_HierarchicalEntitiesAndTemporalStates -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalPortBindingEdgeClosed (6460.6 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"AccrualRuleFacetClosed (1581.3 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"SlidingWindowQuotaSummaryClosed (807.1 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ContentAndBitmaskStateFacetClosed (143499.0 bits)"| G2_MembraneRelationshipsAndSubcontracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| G2_MembraneRelationshipsAndSubcontracts
  G2_MembraneRelationshipsAndSubcontracts -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G2_MembraneRelationshipsAndSubcontracts -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalPortBindingEdgeClosed (6460.6 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"BenchmarkRateObservationFacetClosed (2109.0 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"CompositionalContractFacetClosed (2640.7 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"SeparateTrancheTermsFacetClosed (2394.7 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"JointCovenantRuleFacetClosed (34485.0 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ContractBalanceSnapshotFacetClosed (1739.4 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"CashFlowDecompositionFacetClosed (1823.0 bits)"| G3_HierarchicalFinancialContracts
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| G3_HierarchicalFinancialContracts
  G3_HierarchicalFinancialContracts -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G3_HierarchicalFinancialContracts -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"InstrumentUnitFacetClosed (2150.3 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ExactRationalRateFacetClosed (4719.7 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ConservationAccountFacetClosed (2402.3 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ZeroSumConservationEntryFacetClosed (9199.5 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ZeroSumConservationPostingLineFacetClosed (7068.1 bits)"| G4_ZeroSumMultiCurrencyLedger
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| G4_ZeroSumMultiCurrencyLedger
  G4_ZeroSumMultiCurrencyLedger -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  G4_ZeroSumMultiCurrencyLedger -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"UniversalEntityNodeClosed (5823.1 bits)"| G5_PureUtcCalendarAndSeriesView
  T5_ClosedContractDataBrokerAndLenses <-->|"CalendarOccurrenceFacetClosed (38849.6 bits)"| G5_PureUtcCalendarAndSeriesView
  T7_TimeZoneTranslationAuthority -->|"OperatorTimeZonePreferenceClosed (848.5 bits)"| G5_PureUtcCalendarAndSeriesView
  T7_TimeZoneTranslationAuthority -->|"TimeZoneTransitionRuleClosed (1233.5 bits)"| G5_PureUtcCalendarAndSeriesView
  G5_PureUtcCalendarAndSeriesView -->|"UniversalUtcTemporalAttachmentClosed (1668.1 bits)"| T8_PureUtcTimelineIndex
  T8_PureUtcTimelineIndex <-->|"UniversalUtcWindowQueryClosed (65.0 bits)"| G5_PureUtcCalendarAndSeriesView
  T8_PureUtcTimelineIndex <-->|"UniversalTimelineMatchProjectionClosed (8053.1 bits)"| G5_PureUtcCalendarAndSeriesView
```

Accessible Vector Diagram: [level2_plugin_ecosystem_contracts.svg](level2_plugin_ecosystem_contracts.svg)

## 6. Screen-Reader-Accessible Complete 44-Node 2D Port & Secret-Isolation Matrix

Standalone HTML WCAG 2.2 Matrix: [accessible_port_adjacency_matrix.html](accessible_port_adjacency_matrix.html)

| Black-Box Node Identifier | Vertical Layer (`V0`..`V5`) | Parent `L1` Composite | Swappable Group | Privilege Ring | Accepted Closed Input Contracts | Emitted Closed Output Contracts | Forbidden Secrets (`Z3` Proven `UNSAT`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `EXT_ClientBrowser_MutualTlsUi` | `V5_HumanLocalizationAndWcagPresentation` | `L1_ExternalClient` | `—` | Human Mutual TLS Client (0 Stored Keys) | `—` | `SystemHealthAndOperationsTelemetryClosed (93.6b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `EXT_ExcludedCrawler_Anthropic` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_ExternalAdversary` | `—` | Untrusted Public Internet | `—` | `PerimeterCheckPacket (35.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `EXT_Git_Ssh_CloudDrive_Web` | `V4_EmergentDomainAndAgentApplications` | `L1_ExternalInternet` | `—` | External Remote Endpoints | `DirectMtlsWorkloadHydrationClosed (81920.0b), PostQuantumAgeBackupEnvelope (131104.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `EXT_OfflineLocalAgePqKeystore` | `V0_ImmutableBootAndSlotSubstrate` | `L1_OfflinePki` | `—` | Offline Local Decryption Only | `—` | `—` | `—` |
| `EXT_OfflineRootCaKeystore` | `V0_ImmutableBootAndSlotSubstrate` | `L1_OfflinePki` | `—` | Air-Gapped Offline Hardware | `—` | `—` | `—` |
| `EXT_PeerCellTower` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_PeerTower` | `—` | Unprivileged Peer Service | `DualTowerHlcReplicationFrameClosed (264577.0b)` | `DualTowerHlcReplicationFrameClosed (264577.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `EXT_RunpodCloudApi` | `V4_EmergentDomainAndAgentApplications` | `L1_ExternalRunpod` | `—` | Third-Party Cloud Control API | `ComputeLeaseProvisionPacket (3384.5b)` | `PodContainerLaunchPacketClosed (52.5b)` | `OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `G1_HierarchicalEntitiesAndTemporalStates` | `V4_EmergentDomainAndAgentApplications` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Emergent Workspace | `UniversalEntityNodeClosed (5823.1b), UniversalMembranePortClosed (3362.6b), UniversalBitemporalFacetEnvelopeClosed (265776.6b), EntityWorkspaceProfileFacetClosed (8771.3b), PersonalNoteClosedVersion1 (132961.0b), OperatorTimeZonePreferenceClosed (848.5b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), UniversalUtcTemporalAttachmentClosed (1668.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `G2_MembraneRelationshipsAndSubcontracts` | `V3_CompositionalAlgebraAndRuleCartridges` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL V3 Rule Algebra | `UniversalEntityNodeClosed (5823.1b), UniversalPortBindingEdgeClosed (6460.6b), AccrualRuleFacetClosed (1581.3b), SlidingWindowQuotaSummaryClosed (807.1b), ContentAndBitmaskStateFacetClosed (143499.0b), ExportedArtifactDescriptorClosedVersion1 (11832.0b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), UniversalUtcTemporalAttachmentClosed (1668.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `G3_HierarchicalFinancialContracts` | `V3_CompositionalAlgebraAndRuleCartridges` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL V3 Financial Algebra | `UniversalEntityNodeClosed (5823.1b), UniversalPortBindingEdgeClosed (6460.6b), BenchmarkRateObservationFacetClosed (2109.0b), CompositionalContractFacetClosed (2640.7b), SeparateTrancheTermsFacetClosed (2394.7b), JointCovenantRuleFacetClosed (34485.0b), ContractBalanceSnapshotFacetClosed (1739.4b), CashFlowDecompositionFacetClosed (1823.0b), ExportedArtifactDescriptorClosedVersion1 (11832.0b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), UniversalUtcTemporalAttachmentClosed (1668.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `G4_ZeroSumMultiCurrencyLedger` | `V3_CompositionalAlgebraAndRuleCartridges` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL V3 Conservation Algebra | `UniversalEntityNodeClosed (5823.1b), InstrumentUnitFacetClosed (2150.3b), ExactRationalRateFacetClosed (4719.7b), ConservationAccountFacetClosed (2402.3b), ZeroSumConservationEntryFacetClosed (9199.5b), ZeroSumConservationPostingLineFacetClosed (7068.1b), ExportedArtifactDescriptorClosedVersion1 (11832.0b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), UniversalUtcTemporalAttachmentClosed (1668.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `G5_PureUtcCalendarAndSeriesView` | `V4_EmergentDomainAndAgentApplications` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL V4 Emergent Calendar | `UniversalEntityNodeClosed (5823.1b), CalendarOccurrenceFacetClosed (38849.6b), OperatorTimeZonePreferenceClosed (848.5b), TimeZoneTransitionRuleClosed (1233.5b), UniversalUtcWindowQueryClosed (65.0b), UniversalTimelineMatchProjectionClosed (8053.1b)` | `UniversalUtcTemporalAttachmentClosed (1668.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `K1_Tier1DeclarativePlugin_V1` | `V4_EmergentDomainAndAgentApplications` | `L1_PluginEcosystem` | `optional_plugin` | Zero-Code Declarative Schema | `GroceryItemClosedVersion1 (1326.3b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `K2_Tier2PolyglotSocketPlugin_V2` | `V4_EmergentDomainAndAgentApplications` | `L1_PluginEcosystem` | `optional_plugin` | Sandboxed Plugin User (0 DB Credentials) | `ClosedDomainRecordV2 (1328.6b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `K3_DormantCollectionVaultViewer` | `V4_EmergentDomainAndAgentApplications` | `L1_PluginEcosystem` | `—` | Read/Export Fallback View | `ClosedDomainRecordV2 (1328.6b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `P1_PodCsrAndRamTlsKeygen` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 /run/pod-tls 0400 | `SignedCaFalseServerAuthLeafPacket (20.5b)` | `PodPublicPkcs10CsrPacket (1056.0b), SignedCaFalseServerAuthLeafPacket (20.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `P2_PodMutualTlsAndHttp451Nginx` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Edge Proxy | `PerimeterCheckPacket (35.6b), GlassBoxAgentRpcPacketClosed (131584.0b), SignedCaFalseServerAuthLeafPacket (20.5b)` | `GlassBoxAgentRpcPacketClosed (131584.0b), InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P3_DirectMtlsWorkloadSecretBroker` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 /dev/shm 0600 | `DirectMtlsWorkloadHydrationClosed (81920.0b), GlassBoxAgentRpcPacketClosed (131584.0b), SlotControlSignalPacket (4.0b)` | `DirectMtlsWorkloadHydrationClosed (81920.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P4_ZeroPrivLeaseMonitorAndExitSync` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Lease Monitor | `PodContainerLaunchPacketClosed (52.5b), InferenceSlotsScalarTelemetryClosed (42.4b)` | `SinglePodLeaseReleaseWebhookClosed (6.0b), SlotControlSignalPacket (4.0b), PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `P5A_GlassBoxUi_OpenWebUI` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `swap_pod_agent_harness` | Pod UID 1000 Web Harness | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P5B_AltAgentHarness_Headless` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `swap_pod_agent_harness` | Pod UID 1000 Headless Harness | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P6A_InferenceAlu_LlamaServer` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `swap_pod_inference_engine` | Pod UID 1000 GPU Engine | `PodContainerLaunchPacketClosed (52.5b), InferenceSlotsScalarTelemetryClosed (42.4b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P6B_InferenceAlu_vLLM` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `swap_pod_inference_engine` | Pod UID 1000 GPU Engine | `PodContainerLaunchPacketClosed (52.5b), InferenceSlotsScalarTelemetryClosed (42.4b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P7_WorkspaceSandbox_OpenTerminal` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Workspace | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P8_DynamicMcpBus_Mcpo` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Private MCP Bus | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P9A_WebSearch_Ddgs` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `swap_pod_web_search` | Pod UID 1000 Zero-Secret Search | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P9B_WebSearch_Searxng` | `V4_EmergentDomainAndAgentApplications` | `L1_GlassBoxAgentPod` | `swap_pod_web_search` | Pod UID 1000 Zero-Secret Search | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `R1_LegalRuleMlAndOverlayFeed` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_OpenResearchPerimeter` | `—` | Unprivileged Static Rules | `—` | `PerimeterCheckPacket (35.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S1A_StorageSocketDaemon_PostgreSQL19` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | External Socket Storage Process | `StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), DualTowerHlcReplicationFrameClosed (264577.0b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S1B_StorageSocketDaemon_SQLite3Wal` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | External Socket Storage Process | `StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), DualTowerHlcReplicationFrameClosed (264577.0b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S1C_StorageSocketDaemon_IbmDb2` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | External Socket Storage Process | `StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), DualTowerHlcReplicationFrameClosed (264577.0b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S3_PostQuantumAgeBackupDiode` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_SqlStorageSubsystem` | `—` | Public-Recipient Encryption Diode | `PostQuantumAgeBackupEnvelope (131104.0b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T0_Layer0ImmutableWatchdog` | `V0_ImmutableBootAndSlotSubstrate` | `L1_CellTowerAppliance` | `—` | Kernel-Immutable Watchdog | `—` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T1_MutualTlsAndHttp451Nginx` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_CellTowerAppliance` | `—` | Unprivileged Edge Proxy | `PerimeterCheckPacket (35.6b), SystemHealthAndOperationsTelemetryClosed (93.6b)` | `SystemHealthAndOperationsTelemetryClosed (93.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T2_Layer1SignedSlotUpgrader` | `V0_ImmutableBootAndSlotSubstrate` | `L1_CellTowerAppliance` | `—` | Unprivileged Service User | `SlotControlSignalPacket (4.0b)` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T3_ComputeLeaseBroker_RamOnly` | `V4_EmergentDomainAndAgentApplications` | `L1_CellTowerAppliance` | `—` | Isolated Volatile RAM Actor | `ComputeLeaseProvisionPacket (3384.5b), PodCsrLeaseIpCheckPacket (33.0b), SinglePodLeaseReleaseWebhookClosed (6.0b)` | `ComputeLeaseProvisionPacket (3384.5b), ComputeLeaseScalarTelemetryClosed (66.8b), EmergencyPodWindDownReportClosed (28.0b)` | `OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T4A_OperationalKernel_BEAM` | `V5_HumanLocalizationAndWcagPresentation` | `L1_CellTowerAppliance` | `swap_operational_kernel` | Unprivileged Operational User | `SystemHealthAndOperationsTelemetryClosed (93.6b), SlotControlSignalPacket (4.0b), ComputeLeaseScalarTelemetryClosed (66.8b), EmergencyPodWindDownReportClosed (28.0b)` | `VaultReleaseCommandPacket (7.0b), UniversalEntityNodeClosed (5823.1b), WorkspaceSystemConfigurationClosed (802.0b), ExtendedPodLoadingParametersClosed (80514.2b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), DualTowerHlcReplicationFrameClosed (264577.0b), OperatorTimeZonePreferenceClosed (848.5b), TimeZoneTransitionRuleClosed (1233.5b), UniversalUtcWindowQueryClosed (65.0b), UniversalTimelineMatchProjectionClosed (8053.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T4B_OperationalKernel_Python` | `V5_HumanLocalizationAndWcagPresentation` | `L1_CellTowerAppliance` | `swap_operational_kernel` | Unprivileged Operational User | `SystemHealthAndOperationsTelemetryClosed (93.6b), SlotControlSignalPacket (4.0b), ComputeLeaseScalarTelemetryClosed (66.8b), EmergencyPodWindDownReportClosed (28.0b)` | `VaultReleaseCommandPacket (7.0b), UniversalEntityNodeClosed (5823.1b), WorkspaceSystemConfigurationClosed (802.0b), ExtendedPodLoadingParametersClosed (80514.2b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), DualTowerHlcReplicationFrameClosed (264577.0b), OperatorTimeZonePreferenceClosed (848.5b), TimeZoneTransitionRuleClosed (1233.5b), UniversalUtcWindowQueryClosed (65.0b), UniversalTimelineMatchProjectionClosed (8053.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T5_ClosedContractDataBrokerAndLenses` | `V2_UniversalEntityMembraneAndUtcTimeWaist` | `L1_CellTowerAppliance` | `—` | Unprivileged Universal Waist | `VaultSealedSecretEnvelopeClosed (66786.0b), UniversalEntityNodeClosed (5823.1b), WorkspaceSystemConfigurationClosed (802.0b), ExtendedPodLoadingParametersClosed (80514.2b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), SynchronizationConflictReviewEntryClosed (150593.0b)` | `UniversalUtcTemporalAttachmentClosed (1668.1b), StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), GroceryItemClosedVersion1 (1326.3b), ClosedDomainRecordV2 (1328.6b), UniversalEntityNodeClosed (5823.1b), UniversalMembranePortClosed (3362.6b), UniversalBitemporalFacetEnvelopeClosed (265776.6b), EntityWorkspaceProfileFacetClosed (8771.3b), PersonalNoteClosedVersion1 (132961.0b), UniversalPortBindingEdgeClosed (6460.6b), AccrualRuleFacetClosed (1581.3b), SlidingWindowQuotaSummaryClosed (807.1b), ContentAndBitmaskStateFacetClosed (143499.0b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), BenchmarkRateObservationFacetClosed (2109.0b), CompositionalContractFacetClosed (2640.7b), SeparateTrancheTermsFacetClosed (2394.7b), JointCovenantRuleFacetClosed (34485.0b), ContractBalanceSnapshotFacetClosed (1739.4b), CashFlowDecompositionFacetClosed (1823.0b), InstrumentUnitFacetClosed (2150.3b), ExactRationalRateFacetClosed (4719.7b), ConservationAccountFacetClosed (2402.3b), ZeroSumConservationEntryFacetClosed (9199.5b), ZeroSumConservationPostingLineFacetClosed (7068.1b), CalendarOccurrenceFacetClosed (38849.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T6_DualTowerHlcSyncEngine` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_CellTowerAppliance` | `—` | Unprivileged Operational User | `DualTowerHlcReplicationFrameClosed (264577.0b)` | `DualTowerHlcReplicationFrameClosed (264577.0b), SynchronizationConflictReviewEntryClosed (150593.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T7_TimeZoneTranslationAuthority` | `V5_HumanLocalizationAndWcagPresentation` | `L1_CellTowerAppliance` | `—` | Unprivileged Presentation Timezone | `OperatorTimeZonePreferenceClosed (848.5b), TimeZoneTransitionRuleClosed (1233.5b)` | `OperatorTimeZonePreferenceClosed (848.5b), TimeZoneTransitionRuleClosed (1233.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T8_PureUtcTimelineIndex` | `V2_UniversalEntityMembraneAndUtcTimeWaist` | `L1_CellTowerAppliance` | `—` | Unprivileged Universal Waist | `UniversalUtcWindowQueryClosed (65.0b), UniversalTimelineMatchProjectionClosed (8053.1b), UniversalUtcTemporalAttachmentClosed (1668.1b)` | `UniversalUtcWindowQueryClosed (65.0b), UniversalTimelineMatchProjectionClosed (8053.1b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `V1_EncryptedSecretVaultDaemon` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_SecurityAndPkiVault` | `—` | Isolated Vault Daemon Socket | `VaultReleaseCommandPacket (7.0b)` | `ComputeLeaseProvisionPacket (3384.5b), DirectMtlsWorkloadHydrationClosed (81920.0b), VaultSealedSecretEnvelopeClosed (66786.0b)` | `OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `V2_ConstrainedPodLeafPkiDaemon` | `V1_CryptoPerimeterAndByteStorageLink` | `L1_SecurityAndPkiVault` | `—` | Isolated Constrained PKI Socket | `PodPublicPkcs10CsrPacket (1056.0b)` | `PodCsrLeaseIpCheckPacket (33.0b), SignedCaFalseServerAuthLeafPacket (20.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
