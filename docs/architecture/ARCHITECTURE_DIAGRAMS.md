# Auto-Generated Multi-Layer (`L0 -> L1 -> L2`) Closed-Contract Architecture Atlas

*Deterministically compiled by `open-contract-verifier render-diagrams` from verified `.asn` & topology XML (`0` manual edits, `WCAG 2.2 AA/AAA` screen-reader accessible).*

## 1. `Level 0 / Level 1` — Zoomed-Out Composite Black-Box Constellation

```mermaid
flowchart TB
  L1_ExternalClient["Human & Assistive Client Browser (Standard HTML5 / LiveView over Hardware-Keychain Mutual TLS 1.3; 0 Browser Crypto JS) (1 L2 Black Boxes)"]
  L1_OfflinePki["Air-Gapped Offline Root CA & Post-Quantum Backup Decryption Keystores (2 L2 Black Boxes)"]
  L1_ExternalAdversary["Untrusted Network & Disqualified Enclosure Crawlers (1 L2 Black Boxes)"]
  L1_ExternalRunpod["Third-Party GPU Cloud Control API (1 L2 Black Boxes)"]
  L1_ExternalInternet["Authorized Git Hosts, SSH Targets, Encrypted Cloud Archive & Public Web (1 L2 Black Boxes)"]
  L1_PeerTower["Peer Cell-Tower Appliance (Dual-Tower Hostile-Network Replica) (1 L2 Black Boxes)"]
  L1_OpenResearchPerimeter["Repo 2: open-research-perimeter (Z3 Deontic Contract & HTTP 451 Feed) (1 L2 Black Boxes)"]
  L1_SecurityAndPkiVault["Isolated Server-Side Encrypted Secret Vault (age/sops) & Constrained pathlen:0 Pod Leaf PKI (step-ca/openssl) (2 L2 Black Boxes)"]
  L1_CellTowerAppliance["Composite Box A: Cell-Tower Appliance (Chassis + RAM Lease Broker + Elixir/Phoenix & Python Kernels + Separated Core Time T7/T8) (10 L2 Black Boxes)"]
  L1_PluginEcosystem["Composite Box B: Human-Centered Zero-DDL Closed-Contract Workspace Ecosystem (0 Cross-Box Tentacles) (11 L2 Black Boxes)"]
  L1_SqlStorageSubsystem["Composite Box C: External Socket-Isolated Storage Daemons (PostgreSQL 19 / C-C++ SQLite 3 WAL / IBM DB2; 0 C NIFs) (4 L2 Black Boxes)"]
  L1_GlassBoxAgentPod["Composite Box D: Repo 7 unchained-agent-harness (9-Slot Non-Root Glass-Box GPU Agent Pod) (12 L2 Black Boxes)"]
  L1_CellTowerAppliance -->|"ComputeLeaseProvisionPacket (2104.5b)"| L1_ExternalRunpod
  L1_CellTowerAppliance -->|"DualTowerHlcReplicationFrameClosed (68179.6b)"| L1_PeerTower
  L1_CellTowerAppliance -->|"GroceryItemClosedVersion1 (1326.3b) / ClosedDomainRecordV2 (1328.6b) / DirectoryActorNodeClosedVersion1 (50807.0b) / ActorInteractionLogClosedVersion1 (37952.6b) / ReferenceClockAndTimeZoneContract (571.2b) / HierarchicalKnowledgeNodeClosedVersion2 (141800.6b) / PersonalNoteClosedVersion1 (132961.0b) / ExternalArtifactReferenceClosedVersion1 (183374.4b) / HeldCredentialOrAssetClosedVersion1 (44908.5b) / DownstreamUpdateDependencyClosedVersion1 (37064.0b) / ExportedArtifactDescriptorClosedVersion1 (11832.0b) / TypedCrossArtifactLinkClosedVersion1 (5251.0b) / StageGatedVentureClosedVersion1 (43562.4b) / VentureDeliverableChecklistItemClosedVersion1 (5034.6b) / RecurringOutputChannelClosedVersion1 (24091.1b) / NonOverlappingComplianceIntervalClosedVersion1 (20078.0b) / SlidingWindowAccrualRuleSummaryClosed (627.9b) / MasteryCurriculumTrackClosedVersion1 (3947.0b) / MasteryUnitProgressClosedVersion1 (33391.0b) / FinancialInstrumentClosedVersion1 (3419.5b) / RationalExchangeRateObservationClosedVersion1 (1472.3b) / ChartOfAccountsNodeClosedVersion1 (3452.3b) / LedgerJournalEntryClosedVersion1 (5674.1b) / LedgerJournalLineClosedVersion1 (5021.0b) / FinancialContractClosedVersion1 (36787.7b) / ScheduledCashFlowLegClosedVersion1 (1608.7b) / StandaloneAppointmentClosedVersion1 (39163.8b) / TemporalWindowQueryContract (556.8b) / ResolvedCalendarWindowItemClosed (44584.5b)"| L1_PluginEcosystem
  L1_CellTowerAppliance -->|"VaultReleaseCommandPacket (7.0b)"| L1_SecurityAndPkiVault
  L1_CellTowerAppliance -->|"StorageSocketRpcRequestClosed (264335.4b) / StorageSocketRpcResponseClosed (525166.6b) / DualTowerHlcReplicationFrameClosed (68179.6b)"| L1_SqlStorageSubsystem
  L1_ExternalAdversary -->|"PerimeterCheckPacket (35.6b)"| L1_CellTowerAppliance
  L1_ExternalAdversary -->|"PerimeterCheckPacket (35.6b)"| L1_GlassBoxAgentPod
  L1_ExternalClient -->|"SystemHealthAndOperationsTelemetryClosed (93.6b)"| L1_CellTowerAppliance
  L1_ExternalClient -->|"GlassBoxAgentRpcPacketClosed (131584.0b)"| L1_GlassBoxAgentPod
  L1_ExternalInternet -->|"SlotControlSignalPacket (4.0b)"| L1_CellTowerAppliance
  L1_ExternalRunpod -->|"PodContainerLaunchPacketClosed (60.5b)"| L1_GlassBoxAgentPod
  L1_GlassBoxAgentPod -->|"SinglePodLeaseReleaseWebhookClosed (6.0b)"| L1_CellTowerAppliance
  L1_GlassBoxAgentPod -->|"DirectMtlsWorkloadHydrationClosed (81920.0b) / PostQuantumAgeBackupEnvelope (131104.0b) / GlassBoxAgentRpcPacketClosed (131584.0b)"| L1_ExternalInternet
  L1_GlassBoxAgentPod -->|"PodPublicPkcs10CsrPacket (1056.0b)"| L1_SecurityAndPkiVault
  L1_OpenResearchPerimeter -->|"PerimeterCheckPacket (35.6b)"| L1_CellTowerAppliance
  L1_OpenResearchPerimeter -->|"PerimeterCheckPacket (35.6b)"| L1_GlassBoxAgentPod
  L1_PeerTower -->|"DualTowerHlcReplicationFrameClosed (68179.6b)"| L1_CellTowerAppliance
  L1_PluginEcosystem -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0b) / TemporalCommitmentEnvelopeClosed (44550.3b)"| L1_CellTowerAppliance
  L1_SecurityAndPkiVault -->|"ComputeLeaseProvisionPacket (2104.5b) / VaultSealedSecretEnvelopeClosed (66786.0b) / PodCsrLeaseIpCheckPacket (33.0b)"| L1_CellTowerAppliance
  L1_SecurityAndPkiVault -->|"DirectMtlsWorkloadHydrationClosed (81920.0b) / SignedCaFalseServerAuthLeafPacket (20.5b)"| L1_GlassBoxAgentPod
  L1_SqlStorageSubsystem -->|"PostQuantumAgeBackupEnvelope (131104.0b)"| L1_ExternalInternet
```

Accessible Vector Diagram: [level1_constellation.svg](level1_constellation.svg)

## 2. `Level 2` Zoom-In #1 — Inside `unchained-agent-harness` (Fixed 9-Slot Non-Root UID 1000 Glass-Box GPU Agent Pod)

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: unchained-agent-harness (Fixed 9-Slot Non-Root UID 1000 Glass-Box GPU Agent Pod)"]
    P1_PodCsrAndRamTlsKeygen["P1: Ephemeral RAM ECDSA P-256 TLS Keygen & Public PKCS#10 CSR Emitter"]
    P2_PodMutualTlsAndHttp451Nginx["P2: Pod Mutual TLS 1.3 (:8443 444 Raw Drop) & HTTP 451 Edge Proxy"]
    P3_DirectMtlsWorkloadSecretBroker["P3: Direct Mutual TLS RAM Secret Broker (/dev/shm 0600 ssh-agent & Host-Pinned Proxy)"]
    P4_ZeroPrivLeaseMonitorAndExitSync["P4: Zero-Privilege Lease Monitor & Encrypted Exit Sync (0 Cloud Billing Keys)"]
    P5A_GlassBoxUi_OpenWebUI["P5A: Open WebUI Glass-Box Causal Context Editor (:3000 provider=llama.cpp)"]
    P5B_AltAgentHarness_Headless["P5B: Swappable Alternative Headless / CLI OpenAI-Compatible Agent Harness"]
    P6A_InferenceAlu_LlamaServer["P6A: llama-server CUDA Inference Engine (:8080 256K Native / 512K YaRN)"]
    P6B_InferenceAlu_vLLM["P6B: Swappable vLLM / SGLang CUDA Inference Engine (:8080)"]
    P7_WorkspaceSandbox_OpenTerminal["P7: Open-Terminal Workspace Sandbox (:8001 git, openpyxl, ssh/scp, apt-get/uv)"]
    P8_DynamicMcpBus_Mcpo["P8: Dynamic Private MCP-to-OpenAPI Bus (:8002 mcpo --hot-reload, 0 Edges to P9)"]
    P9A_WebSearch_Ddgs["P9A: Disjoint Public Web Grounding (ddgs Zero-Key Search + mcp-server-fetch)"]
    P9B_WebSearch_Searxng["P9B: Swappable Alternative SearXNG Public Web Search Engine"]
  end
  EXT_ClientBrowser_MutualTlsUi["External Boundary: Standard Accessible Browser over Hardware-Keychain Mutual TLS 1.3 (0 Custom WebCrypto or CSR JS)"]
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
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (60.5 bits)"| P4_ZeroPrivLeaseMonitorAndExitSync
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SinglePodLeaseReleaseWebhookClosed (6.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  P7_WorkspaceSandbox_OpenTerminal <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P8_DynamicMcpBus_Mcpo <-->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SlotControlSignalPacket (4.0 bits)"| P3_DirectMtlsWorkloadSecretBroker
  P3_DirectMtlsWorkloadSecretBroker -->|"DirectMtlsWorkloadHydrationClosed (81920.0 bits)"| EXT_Git_Ssh_CloudDrive_Web
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| EXT_Git_Ssh_CloudDrive_Web
  P7_WorkspaceSandbox_OpenTerminal -->|"GlassBoxAgentRpcPacketClosed (131584.0 bits)"| EXT_Git_Ssh_CloudDrive_Web
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (60.5 bits)"| P6A_InferenceAlu_LlamaServer
  EXT_RunpodCloudApi -->|"PodContainerLaunchPacketClosed (60.5 bits)"| P6B_InferenceAlu_vLLM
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

## 3. `Level 2` Zoom-In #2 — Inside Cell-Tower Appliance, Zero-DDL Plugins & Swappable SQL Storage

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: Cell-Tower Appliance (Elixir/Phoenix BEAM and Python), 13 Zero-DDL Plugins & Swappable SQL Storage"]
    K1_Tier1DeclarativePlugin_V1["K1: Tier-1 Declarative Grocery Cartridge (0 MB RAM, Version 1 via Bidirectional Lens)"]
    K2_Tier2PolyglotSocketPlugin_V2["K2: Tier-2 Sandboxed Polyglot Unix-Socket Grocery Cartridge (ASN.1 DER + 5s Circuit Breaker)"]
    K3_DormantCollectionVaultViewer["K3: Dormant Closed-Record Collection Vault (/data/ Always-On Zero-Plugin Fallback & CSV/JSON Exporter)"]
    M1_PeopleSchoolsAndOrganizations["M1: People, Schools & Organizations (/directory/ — Shared Universities, Professors, Employers, Banks & Contacts)"]
    M2_NotesRulesAndDocumentLinks["M2: Notes, Rules & Document Links (/notes-and-documents/ — Hierarchical Notes, Pathway Rules & Zero-Blob Drive/iCloud/Git Links)"]
    M3_IdsLeasesVehiclesAndUpdates["M3: IDs, Leases, Vehicles & Update Checklists (/ids-and-assets/ — Passports, Visas, Cards, Leases & Renewal Cascade)"]
    M4_ApplicationsProjectsAndPublishing["M4: Applications, Projects & Publishing (/applications-and-publishing/ — Grad School, Jobs, Immigration Filings & Publishing Rhythms)"]
    M5_ResidencyVisasAndWorkHistory["M5: Residency, Visas & Work History (/residency-and-visas/ — Disjoint Status, Travel & Work Timelines + 1,095-Day / 730-Day Quotas)"]
    M6_CoursesAndLanguagePractice["M6: Courses & Language Practice (/courses/ — Structured Levels x Lessons x Skill Checkboxes Progress Grid)"]
    M7_AccountsLoansAndCashFlow["M7: Accounts, Loans & Cash Flow (/finance/ — Zero-Sum Multi-Currency Double-Entry Ledger & Scheduled Payments)"]
    M8_UnifiedCalendarAndMonthView["M8: Unified Calendar & Month Ahead (/calendar/ — Single-Screen Month Grid Across All Workspaces + +3/+7 Day Shift & .ics Feed)"]
    S1A_StorageSocketDaemon_PostgreSQL19["S1A: External PostgreSQL 19 Socket Storage Daemon (ASN.1 DER Socket Contract; 0 In-Process Kernel Drivers)"]
    S1B_StorageSocketDaemon_SQLite3Wal["S1B: External Standalone C/C++ SQLite 3 WAL Socket Storage Daemon (ASN.1 DER Socket Contract; 0 BEAM C NIFs)"]
    S1C_StorageSocketDaemon_IbmDb2["S1C: External IBM Mainframe DB2 Socket Storage Daemon (ASN.1 DER Socket Contract)"]
    S3_PostQuantumAgeBackupDiode["S3: Post-Quantum Encrypted Backup Diode (zstd + age ML-KEM-768 + X25519)"]
    T0_Layer0ImmutableWatchdog["T0: Layer-0 Immutable Boot Watchdog (0555 chattr +i / chflags uchg)"]
    T1_MutualTlsAndHttp451Nginx["T1: Static Mutual TLS 1.3 & HTTP 451 Edge Router (:443 -) :8000/:8001)"]
    T2_Layer1SignedSlotUpgrader["T2: Layer-1 Unprivileged OpenSSH Commit-Verified Blue/Green Slot Upgrader"]
    T3_ComputeLeaseBroker_RamOnly["T3: Isolated RAM-Only Compute Lease & Emergency Wind-Down Broker (0 SQL Edges, 0 Plugin Edges)"]
    T4A_OperationalKernel_BEAM["T4A: Operational Kernel Slot A (Elixir + Phoenix LiveView + Bandit + OTP :asn1 Pure Socket Orchestrator; 0 C NIFs)"]
    T4B_OperationalKernel_Python["T4B: Operational Kernel Slot B (Python FastAPI/Uvicorn + asn1tools Pure Socket Orchestrator; 0 Baked-In DB)"]
    T5_ClosedContractDataBrokerAndLenses["T5: Closed-Contract Data Broker, Bidirectional Lenses & Cross-Artifact Link Bus (ASN.1 DER Socket to Storage)"]
    T6_DualTowerHlcSyncEngine["T6: Dual-Tower HLC Join-Semilattice & Conflict-Preserving Replication Engine (ASN.1 UPER)"]
    T7_ReferenceClockAndZoneAuthority["T7: Separated Core Time Plumbing #1 — Reference Clock & Active Timezone Authority"]
    T8_TemporalTimelineIndex["T8: Separated Core Time Plumbing #2 — Domain-Blind 3-Species Timeline Index & Single-Query Month Window Resolver"]
  end
  EXT_ClientBrowser_MutualTlsUi["External Boundary: Standard Accessible Browser over Hardware-Keychain Mutual TLS 1.3 (0 Custom WebCrypto or CSR JS)"]
  EXT_ExcludedCrawler_Anthropic["External Boundary: Disqualified Enclosure Crawler / AS399358 Adversary"]
  EXT_Git_Ssh_CloudDrive_Web["External Boundary: External Git Hosts, SSH Servers, Encrypted Cloud Backup & Public Web"]
  EXT_PeerCellTower["External Boundary: Peer Cell-Tower Appliance (Bidirectional HLC Replica)"]
  EXT_RunpodCloudApi["External Boundary: GPU Cloud Provider Control Plane API"]
  P4_ZeroPrivLeaseMonitorAndExitSync["External Boundary: P4: Zero-Privilege Lease Monitor & Encrypted Exit Sync (0 Cloud Billing Keys)"]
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
  V1_EncryptedSecretVaultDaemon <-->|"ComputeLeaseProvisionPacket (2104.5 bits)"| T3_ComputeLeaseBroker_RamOnly
  T3_ComputeLeaseBroker_RamOnly <-->|"ComputeLeaseProvisionPacket (2104.5 bits)"| EXT_RunpodCloudApi
  V1_EncryptedSecretVaultDaemon -->|"VaultSealedSecretEnvelopeClosed (66786.0 bits) [Sealed:ServerAtRestVaultKey]"| T5_ClosedContractDataBrokerAndLenses
  V2_ConstrainedPodLeafPkiDaemon <-->|"PodCsrLeaseIpCheckPacket (33.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  P4_ZeroPrivLeaseMonitorAndExitSync -->|"SinglePodLeaseReleaseWebhookClosed (6.0 bits)"| T3_ComputeLeaseBroker_RamOnly
  S3_PostQuantumAgeBackupDiode -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| EXT_Git_Ssh_CloudDrive_Web
  T6_DualTowerHlcSyncEngine -->|"DualTowerHlcReplicationFrameClosed (68179.6 bits) [Sealed:ServerAtRestVaultKey]"| EXT_PeerCellTower
  EXT_PeerCellTower -->|"DualTowerHlcReplicationFrameClosed (68179.6 bits) [Sealed:ServerAtRestVaultKey]"| T6_DualTowerHlcSyncEngine
  T1_MutualTlsAndHttp451Nginx <-->|"SystemHealthAndOperationsTelemetryClosed (93.6 bits)"| T4A_OperationalKernel_BEAM
  T1_MutualTlsAndHttp451Nginx <-->|"SystemHealthAndOperationsTelemetryClosed (93.6 bits)"| T4B_OperationalKernel_Python
  T2_Layer1SignedSlotUpgrader -->|"SlotControlSignalPacket (4.0 bits)"| T4A_OperationalKernel_BEAM
  T2_Layer1SignedSlotUpgrader -->|"SlotControlSignalPacket (4.0 bits)"| T4B_OperationalKernel_Python
  T3_ComputeLeaseBroker_RamOnly -->|"ComputeLeaseScalarTelemetryClosed (66.8 bits)"| T4A_OperationalKernel_BEAM
  T3_ComputeLeaseBroker_RamOnly -->|"ComputeLeaseScalarTelemetryClosed (66.8 bits)"| T4B_OperationalKernel_Python
  T3_ComputeLeaseBroker_RamOnly -->|"EmergencyPodWindDownReportClosed (28.0 bits)"| T4A_OperationalKernel_BEAM
  T3_ComputeLeaseBroker_RamOnly -->|"EmergencyPodWindDownReportClosed (28.0 bits)"| T4B_OperationalKernel_Python
  T4A_OperationalKernel_BEAM <-->|"ClosedDomainRecordV2 (1328.6 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"ClosedDomainRecordV2 (1328.6 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"WorkspaceSystemConfigurationClosed (1314.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"WorkspaceSystemConfigurationClosed (1314.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"ExtendedPodLoadingParametersClosed (80514.2 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"ExtendedPodLoadingParametersClosed (80514.2 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4B_OperationalKernel_Python <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM -->|"DualTowerHlcReplicationFrameClosed (68179.6 bits) [Sealed:ServerAtRestVaultKey]"| T6_DualTowerHlcSyncEngine
  T4B_OperationalKernel_Python -->|"DualTowerHlcReplicationFrameClosed (68179.6 bits) [Sealed:ServerAtRestVaultKey]"| T6_DualTowerHlcSyncEngine
  T6_DualTowerHlcSyncEngine -->|"SynchronizationConflictReviewEntryClosed (150593.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T4A_OperationalKernel_BEAM <-->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| T7_ReferenceClockAndZoneAuthority
  T4B_OperationalKernel_Python <-->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| T7_ReferenceClockAndZoneAuthority
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| T8_TemporalTimelineIndex
  T4A_OperationalKernel_BEAM <-->|"TemporalWindowQueryContract (556.8 bits)"| T8_TemporalTimelineIndex
  T4B_OperationalKernel_Python <-->|"TemporalWindowQueryContract (556.8 bits)"| T8_TemporalTimelineIndex
  T4A_OperationalKernel_BEAM <-->|"ResolvedCalendarWindowItemClosed (44584.5 bits)"| T8_TemporalTimelineIndex
  T4B_OperationalKernel_Python <-->|"ResolvedCalendarWindowItemClosed (44584.5 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcRequestClosed (264335.4 bits) [Sealed:ServerAtRestVaultKey]"| S1A_StorageSocketDaemon_PostgreSQL19
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcRequestClosed (264335.4 bits) [Sealed:ServerAtRestVaultKey]"| S1B_StorageSocketDaemon_SQLite3Wal
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcRequestClosed (264335.4 bits) [Sealed:ServerAtRestVaultKey]"| S1C_StorageSocketDaemon_IbmDb2
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcResponseClosed (525166.6 bits) [Sealed:ServerAtRestVaultKey]"| S1A_StorageSocketDaemon_PostgreSQL19
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcResponseClosed (525166.6 bits) [Sealed:ServerAtRestVaultKey]"| S1B_StorageSocketDaemon_SQLite3Wal
  T5_ClosedContractDataBrokerAndLenses <-->|"StorageSocketRpcResponseClosed (525166.6 bits) [Sealed:ServerAtRestVaultKey]"| S1C_StorageSocketDaemon_IbmDb2
  T6_DualTowerHlcSyncEngine <-->|"DualTowerHlcReplicationFrameClosed (68179.6 bits) [Sealed:ServerAtRestVaultKey]"| S1A_StorageSocketDaemon_PostgreSQL19
  T6_DualTowerHlcSyncEngine <-->|"DualTowerHlcReplicationFrameClosed (68179.6 bits) [Sealed:ServerAtRestVaultKey]"| S1B_StorageSocketDaemon_SQLite3Wal
  T6_DualTowerHlcSyncEngine <-->|"DualTowerHlcReplicationFrameClosed (68179.6 bits) [Sealed:ServerAtRestVaultKey]"| S1C_StorageSocketDaemon_IbmDb2
  S1A_StorageSocketDaemon_PostgreSQL19 -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  S1B_StorageSocketDaemon_SQLite3Wal -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  S1C_StorageSocketDaemon_IbmDb2 -->|"PostQuantumAgeBackupEnvelope (131104.0 bits) [Sealed:OfflineAgePqPrivateKey]"| S3_PostQuantumAgeBackupDiode
  T5_ClosedContractDataBrokerAndLenses <-->|"GroceryItemClosedVersion1 (1326.3 bits)"| K1_Tier1DeclarativePlugin_V1
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K2_Tier2PolyglotSocketPlugin_V2
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K3_DormantCollectionVaultViewer
  T5_ClosedContractDataBrokerAndLenses <-->|"DirectoryActorNodeClosedVersion1 (50807.0 bits)"| M1_PeopleSchoolsAndOrganizations
  T5_ClosedContractDataBrokerAndLenses <-->|"ActorInteractionLogClosedVersion1 (37952.6 bits)"| M1_PeopleSchoolsAndOrganizations
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M1_PeopleSchoolsAndOrganizations
  M1_PeopleSchoolsAndOrganizations -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M1_PeopleSchoolsAndOrganizations -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"HierarchicalKnowledgeNodeClosedVersion2 (141800.6 bits)"| M2_NotesRulesAndDocumentLinks
  T5_ClosedContractDataBrokerAndLenses <-->|"PersonalNoteClosedVersion1 (132961.0 bits)"| M2_NotesRulesAndDocumentLinks
  T5_ClosedContractDataBrokerAndLenses <-->|"ExternalArtifactReferenceClosedVersion1 (183374.4 bits)"| M2_NotesRulesAndDocumentLinks
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M2_NotesRulesAndDocumentLinks
  M2_NotesRulesAndDocumentLinks -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M2_NotesRulesAndDocumentLinks -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"HeldCredentialOrAssetClosedVersion1 (44908.5 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T5_ClosedContractDataBrokerAndLenses <-->|"DownstreamUpdateDependencyClosedVersion1 (37064.0 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M3_IdsLeasesVehiclesAndUpdates
  M3_IdsLeasesVehiclesAndUpdates -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M3_IdsLeasesVehiclesAndUpdates -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"StageGatedVentureClosedVersion1 (43562.4 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"VentureDeliverableChecklistItemClosedVersion1 (5034.6 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"RecurringOutputChannelClosedVersion1 (24091.1 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M4_ApplicationsProjectsAndPublishing
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M4_ApplicationsProjectsAndPublishing
  M4_ApplicationsProjectsAndPublishing -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M4_ApplicationsProjectsAndPublishing -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"NonOverlappingComplianceIntervalClosedVersion1 (20078.0 bits)"| M5_ResidencyVisasAndWorkHistory
  T5_ClosedContractDataBrokerAndLenses <-->|"SlidingWindowAccrualRuleSummaryClosed (627.9 bits)"| M5_ResidencyVisasAndWorkHistory
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M5_ResidencyVisasAndWorkHistory
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M5_ResidencyVisasAndWorkHistory
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M5_ResidencyVisasAndWorkHistory
  M5_ResidencyVisasAndWorkHistory -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M5_ResidencyVisasAndWorkHistory -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"MasteryCurriculumTrackClosedVersion1 (3947.0 bits)"| M6_CoursesAndLanguagePractice
  T5_ClosedContractDataBrokerAndLenses <-->|"MasteryUnitProgressClosedVersion1 (33391.0 bits)"| M6_CoursesAndLanguagePractice
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M6_CoursesAndLanguagePractice
  M6_CoursesAndLanguagePractice -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T5_ClosedContractDataBrokerAndLenses <-->|"FinancialInstrumentClosedVersion1 (3419.5 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"RationalExchangeRateObservationClosedVersion1 (1472.3 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"ChartOfAccountsNodeClosedVersion1 (3452.3 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"LedgerJournalEntryClosedVersion1 (5674.1 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"LedgerJournalLineClosedVersion1 (5021.0 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"FinancialContractClosedVersion1 (36787.7 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"ScheduledCashFlowLegClosedVersion1 (1608.7 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M7_AccountsLoansAndCashFlow
  M7_AccountsLoansAndCashFlow -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M7_AccountsLoansAndCashFlow -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"StandaloneAppointmentClosedVersion1 (39163.8 bits)"| M8_UnifiedCalendarAndMonthView
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M8_UnifiedCalendarAndMonthView
  M8_UnifiedCalendarAndMonthView -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T8_TemporalTimelineIndex <-->|"TemporalWindowQueryContract (556.8 bits)"| M8_UnifiedCalendarAndMonthView
  T8_TemporalTimelineIndex <-->|"ResolvedCalendarWindowItemClosed (44584.5 bits)"| M8_UnifiedCalendarAndMonthView
```

Accessible Vector Diagram: [level2_cell_tower_plugins_storage.svg](level2_cell_tower_plugins_storage.svg)

## 4. `Level 2` Zoom-In #3 — Complete 13-Node Zero-DDL Plugin Ecosystem & Cross-Contract Projections

```mermaid
flowchart TB
  subgraph ZoomedView["Level 2 Zoom-In: Complete 13-Node Zero-DDL Plugin Ecosystem & T5 Broker-Mediated Cross-Contract Projections"]
    K1_Tier1DeclarativePlugin_V1["K1: Tier-1 Declarative Grocery Cartridge (0 MB RAM, Version 1 via Bidirectional Lens)"]
    K2_Tier2PolyglotSocketPlugin_V2["K2: Tier-2 Sandboxed Polyglot Unix-Socket Grocery Cartridge (ASN.1 DER + 5s Circuit Breaker)"]
    K3_DormantCollectionVaultViewer["K3: Dormant Closed-Record Collection Vault (/data/ Always-On Zero-Plugin Fallback & CSV/JSON Exporter)"]
    M1_PeopleSchoolsAndOrganizations["M1: People, Schools & Organizations (/directory/ — Shared Universities, Professors, Employers, Banks & Contacts)"]
    M2_NotesRulesAndDocumentLinks["M2: Notes, Rules & Document Links (/notes-and-documents/ — Hierarchical Notes, Pathway Rules & Zero-Blob Drive/iCloud/Git Links)"]
    M3_IdsLeasesVehiclesAndUpdates["M3: IDs, Leases, Vehicles & Update Checklists (/ids-and-assets/ — Passports, Visas, Cards, Leases & Renewal Cascade)"]
    M4_ApplicationsProjectsAndPublishing["M4: Applications, Projects & Publishing (/applications-and-publishing/ — Grad School, Jobs, Immigration Filings & Publishing Rhythms)"]
    M5_ResidencyVisasAndWorkHistory["M5: Residency, Visas & Work History (/residency-and-visas/ — Disjoint Status, Travel & Work Timelines + 1,095-Day / 730-Day Quotas)"]
    M6_CoursesAndLanguagePractice["M6: Courses & Language Practice (/courses/ — Structured Levels x Lessons x Skill Checkboxes Progress Grid)"]
    M7_AccountsLoansAndCashFlow["M7: Accounts, Loans & Cash Flow (/finance/ — Zero-Sum Multi-Currency Double-Entry Ledger & Scheduled Payments)"]
    M8_UnifiedCalendarAndMonthView["M8: Unified Calendar & Month Ahead (/calendar/ — Single-Screen Month Grid Across All Workspaces + +3/+7 Day Shift & .ics Feed)"]
  end
  T5_ClosedContractDataBrokerAndLenses["External Boundary: T5: Closed-Contract Data Broker, Bidirectional Lenses & Cross-Artifact Link Bus (ASN.1 DER Socket to Storage)"]
  T7_ReferenceClockAndZoneAuthority["External Boundary: T7: Separated Core Time Plumbing #1 — Reference Clock & Active Timezone Authority"]
  T8_TemporalTimelineIndex["External Boundary: T8: Separated Core Time Plumbing #2 — Domain-Blind 3-Species Timeline Index & Single-Query Month Window Resolver"]
  T5_ClosedContractDataBrokerAndLenses <-->|"GroceryItemClosedVersion1 (1326.3 bits)"| K1_Tier1DeclarativePlugin_V1
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K2_Tier2PolyglotSocketPlugin_V2
  T5_ClosedContractDataBrokerAndLenses <-->|"ClosedDomainRecordV2 (1328.6 bits)"| K3_DormantCollectionVaultViewer
  T5_ClosedContractDataBrokerAndLenses <-->|"DirectoryActorNodeClosedVersion1 (50807.0 bits)"| M1_PeopleSchoolsAndOrganizations
  T5_ClosedContractDataBrokerAndLenses <-->|"ActorInteractionLogClosedVersion1 (37952.6 bits)"| M1_PeopleSchoolsAndOrganizations
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M1_PeopleSchoolsAndOrganizations
  M1_PeopleSchoolsAndOrganizations -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M1_PeopleSchoolsAndOrganizations -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"HierarchicalKnowledgeNodeClosedVersion2 (141800.6 bits)"| M2_NotesRulesAndDocumentLinks
  T5_ClosedContractDataBrokerAndLenses <-->|"PersonalNoteClosedVersion1 (132961.0 bits)"| M2_NotesRulesAndDocumentLinks
  T5_ClosedContractDataBrokerAndLenses <-->|"ExternalArtifactReferenceClosedVersion1 (183374.4 bits)"| M2_NotesRulesAndDocumentLinks
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M2_NotesRulesAndDocumentLinks
  M2_NotesRulesAndDocumentLinks -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M2_NotesRulesAndDocumentLinks -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"HeldCredentialOrAssetClosedVersion1 (44908.5 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T5_ClosedContractDataBrokerAndLenses <-->|"DownstreamUpdateDependencyClosedVersion1 (37064.0 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M3_IdsLeasesVehiclesAndUpdates
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M3_IdsLeasesVehiclesAndUpdates
  M3_IdsLeasesVehiclesAndUpdates -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M3_IdsLeasesVehiclesAndUpdates -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"StageGatedVentureClosedVersion1 (43562.4 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"VentureDeliverableChecklistItemClosedVersion1 (5034.6 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"RecurringOutputChannelClosedVersion1 (24091.1 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M4_ApplicationsProjectsAndPublishing
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M4_ApplicationsProjectsAndPublishing
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M4_ApplicationsProjectsAndPublishing
  M4_ApplicationsProjectsAndPublishing -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M4_ApplicationsProjectsAndPublishing -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"NonOverlappingComplianceIntervalClosedVersion1 (20078.0 bits)"| M5_ResidencyVisasAndWorkHistory
  T5_ClosedContractDataBrokerAndLenses <-->|"SlidingWindowAccrualRuleSummaryClosed (627.9 bits)"| M5_ResidencyVisasAndWorkHistory
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M5_ResidencyVisasAndWorkHistory
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M5_ResidencyVisasAndWorkHistory
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M5_ResidencyVisasAndWorkHistory
  M5_ResidencyVisasAndWorkHistory -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M5_ResidencyVisasAndWorkHistory -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"MasteryCurriculumTrackClosedVersion1 (3947.0 bits)"| M6_CoursesAndLanguagePractice
  T5_ClosedContractDataBrokerAndLenses <-->|"MasteryUnitProgressClosedVersion1 (33391.0 bits)"| M6_CoursesAndLanguagePractice
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M6_CoursesAndLanguagePractice
  M6_CoursesAndLanguagePractice -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  T5_ClosedContractDataBrokerAndLenses <-->|"FinancialInstrumentClosedVersion1 (3419.5 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"RationalExchangeRateObservationClosedVersion1 (1472.3 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"ChartOfAccountsNodeClosedVersion1 (3452.3 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"LedgerJournalEntryClosedVersion1 (5674.1 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"LedgerJournalLineClosedVersion1 (5021.0 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"FinancialContractClosedVersion1 (36787.7 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"ScheduledCashFlowLegClosedVersion1 (1608.7 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| M7_AccountsLoansAndCashFlow
  T5_ClosedContractDataBrokerAndLenses <-->|"TypedCrossArtifactLinkClosedVersion1 (5251.0 bits)"| M7_AccountsLoansAndCashFlow
  M7_AccountsLoansAndCashFlow -->|"ExportedArtifactDescriptorClosedVersion1 (11832.0 bits)"| T5_ClosedContractDataBrokerAndLenses
  M7_AccountsLoansAndCashFlow -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T5_ClosedContractDataBrokerAndLenses <-->|"StandaloneAppointmentClosedVersion1 (39163.8 bits)"| M8_UnifiedCalendarAndMonthView
  T7_ReferenceClockAndZoneAuthority -->|"ReferenceClockAndTimeZoneContract (571.2 bits)"| M8_UnifiedCalendarAndMonthView
  M8_UnifiedCalendarAndMonthView -->|"TemporalCommitmentEnvelopeClosed (44550.3 bits)"| T8_TemporalTimelineIndex
  T8_TemporalTimelineIndex <-->|"TemporalWindowQueryContract (556.8 bits)"| M8_UnifiedCalendarAndMonthView
  T8_TemporalTimelineIndex <-->|"ResolvedCalendarWindowItemClosed (44584.5 bits)"| M8_UnifiedCalendarAndMonthView
```

Accessible Vector Diagram: [level2_plugin_ecosystem_contracts.svg](level2_plugin_ecosystem_contracts.svg)

## 5. Screen-Reader-Accessible Complete 47-Node Port & Secret-Isolation Matrix

Standalone HTML WCAG 2.2 Matrix: [accessible_port_adjacency_matrix.html](accessible_port_adjacency_matrix.html)

| Black-Box Node Identifier | Parent `L1` Composite | Swappable Group | Privilege Ring | Accepted Closed Input Contracts | Emitted Closed Output Contracts | Forbidden Secrets (`Z3` Proven `UNSAT`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `EXT_ClientBrowser_MutualTlsUi` | `L1_ExternalClient` | `—` | Human Mutual TLS Client (0 Stored Keys) | `—` | `SystemHealthAndOperationsTelemetryClosed (93.6b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `EXT_ExcludedCrawler_Anthropic` | `L1_ExternalAdversary` | `—` | Untrusted Public Internet | `—` | `PerimeterCheckPacket (35.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `EXT_Git_Ssh_CloudDrive_Web` | `L1_ExternalInternet` | `—` | External Remote Endpoints | `DirectMtlsWorkloadHydrationClosed (81920.0b), PostQuantumAgeBackupEnvelope (131104.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `EXT_OfflineLocalAgePqKeystore` | `L1_OfflinePki` | `—` | Offline Local Decryption Only | `—` | `—` | `—` |
| `EXT_OfflineRootCaKeystore` | `L1_OfflinePki` | `—` | Air-Gapped Offline Hardware | `—` | `—` | `—` |
| `EXT_PeerCellTower` | `L1_PeerTower` | `—` | Unprivileged Peer Service | `DualTowerHlcReplicationFrameClosed (68179.6b)` | `DualTowerHlcReplicationFrameClosed (68179.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `EXT_RunpodCloudApi` | `L1_ExternalRunpod` | `—` | Third-Party Cloud Control API | `ComputeLeaseProvisionPacket (2104.5b)` | `PodContainerLaunchPacketClosed (60.5b)` | `OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `K1_Tier1DeclarativePlugin_V1` | `L1_PluginEcosystem` | `optional_plugin` | Zero-Code Declarative Schema | `GroceryItemClosedVersion1 (1326.3b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `K2_Tier2PolyglotSocketPlugin_V2` | `L1_PluginEcosystem` | `optional_plugin` | Sandboxed Plugin User (0 DB Credentials) | `ClosedDomainRecordV2 (1328.6b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `K3_DormantCollectionVaultViewer` | `L1_PluginEcosystem` | `—` | Read/Export Fallback View | `ClosedDomainRecordV2 (1328.6b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M1_PeopleSchoolsAndOrganizations` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `DirectoryActorNodeClosedVersion1 (50807.0b), ActorInteractionLogClosedVersion1 (37952.6b), ReferenceClockAndTimeZoneContract (571.2b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), TemporalCommitmentEnvelopeClosed (44550.3b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M2_NotesRulesAndDocumentLinks` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `HierarchicalKnowledgeNodeClosedVersion2 (141800.6b), PersonalNoteClosedVersion1 (132961.0b), ExternalArtifactReferenceClosedVersion1 (183374.4b), ReferenceClockAndTimeZoneContract (571.2b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), TemporalCommitmentEnvelopeClosed (44550.3b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M3_IdsLeasesVehiclesAndUpdates` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `HeldCredentialOrAssetClosedVersion1 (44908.5b), DownstreamUpdateDependencyClosedVersion1 (37064.0b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b), ReferenceClockAndTimeZoneContract (571.2b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), TemporalCommitmentEnvelopeClosed (44550.3b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M4_ApplicationsProjectsAndPublishing` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `StageGatedVentureClosedVersion1 (43562.4b), VentureDeliverableChecklistItemClosedVersion1 (5034.6b), RecurringOutputChannelClosedVersion1 (24091.1b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b), ReferenceClockAndTimeZoneContract (571.2b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), TemporalCommitmentEnvelopeClosed (44550.3b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M5_ResidencyVisasAndWorkHistory` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `NonOverlappingComplianceIntervalClosedVersion1 (20078.0b), SlidingWindowAccrualRuleSummaryClosed (627.9b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b), ReferenceClockAndTimeZoneContract (571.2b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), TemporalCommitmentEnvelopeClosed (44550.3b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M6_CoursesAndLanguagePractice` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `MasteryCurriculumTrackClosedVersion1 (3947.0b), MasteryUnitProgressClosedVersion1 (33391.0b), ReferenceClockAndTimeZoneContract (571.2b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M7_AccountsLoansAndCashFlow` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `FinancialInstrumentClosedVersion1 (3419.5b), RationalExchangeRateObservationClosedVersion1 (1472.3b), ChartOfAccountsNodeClosedVersion1 (3452.3b), LedgerJournalEntryClosedVersion1 (5674.1b), LedgerJournalLineClosedVersion1 (5021.0b), FinancialContractClosedVersion1 (36787.7b), ScheduledCashFlowLegClosedVersion1 (1608.7b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b)` | `ExportedArtifactDescriptorClosedVersion1 (11832.0b), TemporalCommitmentEnvelopeClosed (44550.3b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `M8_UnifiedCalendarAndMonthView` | `L1_PluginEcosystem` | `optional_plugin` | Zero-DDL Closed-Contract Workspace | `StandaloneAppointmentClosedVersion1 (39163.8b), ReferenceClockAndTimeZoneContract (571.2b), TemporalWindowQueryContract (556.8b), ResolvedCalendarWindowItemClosed (44584.5b)` | `TemporalCommitmentEnvelopeClosed (44550.3b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `P1_PodCsrAndRamTlsKeygen` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 /run/pod-tls 0400 | `SignedCaFalseServerAuthLeafPacket (20.5b)` | `PodPublicPkcs10CsrPacket (1056.0b), SignedCaFalseServerAuthLeafPacket (20.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `P2_PodMutualTlsAndHttp451Nginx` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Edge Proxy | `PerimeterCheckPacket (35.6b), GlassBoxAgentRpcPacketClosed (131584.0b), SignedCaFalseServerAuthLeafPacket (20.5b)` | `GlassBoxAgentRpcPacketClosed (131584.0b), InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P3_DirectMtlsWorkloadSecretBroker` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 /dev/shm 0600 | `DirectMtlsWorkloadHydrationClosed (81920.0b), GlassBoxAgentRpcPacketClosed (131584.0b), SlotControlSignalPacket (4.0b)` | `DirectMtlsWorkloadHydrationClosed (81920.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P4_ZeroPrivLeaseMonitorAndExitSync` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Lease Monitor | `PodContainerLaunchPacketClosed (60.5b), InferenceSlotsScalarTelemetryClosed (42.4b)` | `SinglePodLeaseReleaseWebhookClosed (6.0b), SlotControlSignalPacket (4.0b), PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `P5A_GlassBoxUi_OpenWebUI` | `L1_GlassBoxAgentPod` | `swap_pod_agent_harness` | Pod UID 1000 Web Harness | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P5B_AltAgentHarness_Headless` | `L1_GlassBoxAgentPod` | `swap_pod_agent_harness` | Pod UID 1000 Headless Harness | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `SlotControlSignalPacket (4.0b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P6A_InferenceAlu_LlamaServer` | `L1_GlassBoxAgentPod` | `swap_pod_inference_engine` | Pod UID 1000 GPU Engine | `PodContainerLaunchPacketClosed (60.5b), InferenceSlotsScalarTelemetryClosed (42.4b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P6B_InferenceAlu_vLLM` | `L1_GlassBoxAgentPod` | `swap_pod_inference_engine` | Pod UID 1000 GPU Engine | `PodContainerLaunchPacketClosed (60.5b), InferenceSlotsScalarTelemetryClosed (42.4b), GlassBoxAgentRpcPacketClosed (131584.0b)` | `InferenceSlotsScalarTelemetryClosed (42.4b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P7_WorkspaceSandbox_OpenTerminal` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Workspace | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P8_DynamicMcpBus_Mcpo` | `L1_GlassBoxAgentPod` | `—` | Pod UID 1000 Private MCP Bus | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P9A_WebSearch_Ddgs` | `L1_GlassBoxAgentPod` | `swap_pod_web_search` | Pod UID 1000 Zero-Secret Search | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `P9B_WebSearch_Searxng` | `L1_GlassBoxAgentPod` | `swap_pod_web_search` | Pod UID 1000 Zero-Secret Search | `GlassBoxAgentRpcPacketClosed (131584.0b)` | `—` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey` |
| `R1_LegalRuleMlAndOverlayFeed` | `L1_OpenResearchPerimeter` | `—` | Unprivileged Static Rules | `—` | `PerimeterCheckPacket (35.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S1A_StorageSocketDaemon_PostgreSQL19` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | External Socket Storage Process | `StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), DualTowerHlcReplicationFrameClosed (68179.6b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S1B_StorageSocketDaemon_SQLite3Wal` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | External Socket Storage Process | `StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), DualTowerHlcReplicationFrameClosed (68179.6b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S1C_StorageSocketDaemon_IbmDb2` | `L1_SqlStorageSubsystem` | `swap_sql_storage_engine` | External Socket Storage Process | `StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), DualTowerHlcReplicationFrameClosed (68179.6b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `S3_PostQuantumAgeBackupDiode` | `L1_SqlStorageSubsystem` | `—` | Public-Recipient Encryption Diode | `PostQuantumAgeBackupEnvelope (131104.0b)` | `PostQuantumAgeBackupEnvelope (131104.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T0_Layer0ImmutableWatchdog` | `L1_CellTowerAppliance` | `—` | Kernel-Immutable Watchdog | `—` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T1_MutualTlsAndHttp451Nginx` | `L1_CellTowerAppliance` | `—` | Unprivileged Edge Proxy | `PerimeterCheckPacket (35.6b), SystemHealthAndOperationsTelemetryClosed (93.6b)` | `SystemHealthAndOperationsTelemetryClosed (93.6b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T2_Layer1SignedSlotUpgrader` | `L1_CellTowerAppliance` | `—` | Unprivileged Service User | `SlotControlSignalPacket (4.0b)` | `SlotControlSignalPacket (4.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T3_ComputeLeaseBroker_RamOnly` | `L1_CellTowerAppliance` | `—` | Isolated Volatile RAM Actor | `ComputeLeaseProvisionPacket (2104.5b), PodCsrLeaseIpCheckPacket (33.0b), SinglePodLeaseReleaseWebhookClosed (6.0b)` | `ComputeLeaseProvisionPacket (2104.5b), ComputeLeaseScalarTelemetryClosed (66.8b), EmergencyPodWindDownReportClosed (28.0b)` | `OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T4A_OperationalKernel_BEAM` | `L1_CellTowerAppliance` | `swap_operational_kernel` | Unprivileged Operational User | `SystemHealthAndOperationsTelemetryClosed (93.6b), SlotControlSignalPacket (4.0b), ComputeLeaseScalarTelemetryClosed (66.8b), EmergencyPodWindDownReportClosed (28.0b)` | `VaultReleaseCommandPacket (7.0b), ClosedDomainRecordV2 (1328.6b), WorkspaceSystemConfigurationClosed (1314.0b), ExtendedPodLoadingParametersClosed (80514.2b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b), DualTowerHlcReplicationFrameClosed (68179.6b), ReferenceClockAndTimeZoneContract (571.2b), TemporalWindowQueryContract (556.8b), ResolvedCalendarWindowItemClosed (44584.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T4B_OperationalKernel_Python` | `L1_CellTowerAppliance` | `swap_operational_kernel` | Unprivileged Operational User | `SystemHealthAndOperationsTelemetryClosed (93.6b), SlotControlSignalPacket (4.0b), ComputeLeaseScalarTelemetryClosed (66.8b), EmergencyPodWindDownReportClosed (28.0b)` | `VaultReleaseCommandPacket (7.0b), ClosedDomainRecordV2 (1328.6b), WorkspaceSystemConfigurationClosed (1314.0b), ExtendedPodLoadingParametersClosed (80514.2b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b), DualTowerHlcReplicationFrameClosed (68179.6b), ReferenceClockAndTimeZoneContract (571.2b), TemporalWindowQueryContract (556.8b), ResolvedCalendarWindowItemClosed (44584.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T5_ClosedContractDataBrokerAndLenses` | `L1_CellTowerAppliance` | `—` | Unprivileged Operational User | `VaultSealedSecretEnvelopeClosed (66786.0b), ClosedDomainRecordV2 (1328.6b), WorkspaceSystemConfigurationClosed (1314.0b), ExtendedPodLoadingParametersClosed (80514.2b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b), SynchronizationConflictReviewEntryClosed (150593.0b)` | `StorageSocketRpcRequestClosed (264335.4b), StorageSocketRpcResponseClosed (525166.6b), GroceryItemClosedVersion1 (1326.3b), ClosedDomainRecordV2 (1328.6b), DirectoryActorNodeClosedVersion1 (50807.0b), ActorInteractionLogClosedVersion1 (37952.6b), HierarchicalKnowledgeNodeClosedVersion2 (141800.6b), PersonalNoteClosedVersion1 (132961.0b), ExternalArtifactReferenceClosedVersion1 (183374.4b), HeldCredentialOrAssetClosedVersion1 (44908.5b), DownstreamUpdateDependencyClosedVersion1 (37064.0b), ExportedArtifactDescriptorClosedVersion1 (11832.0b), TypedCrossArtifactLinkClosedVersion1 (5251.0b), StageGatedVentureClosedVersion1 (43562.4b), VentureDeliverableChecklistItemClosedVersion1 (5034.6b), RecurringOutputChannelClosedVersion1 (24091.1b), NonOverlappingComplianceIntervalClosedVersion1 (20078.0b), SlidingWindowAccrualRuleSummaryClosed (627.9b), MasteryCurriculumTrackClosedVersion1 (3947.0b), MasteryUnitProgressClosedVersion1 (33391.0b), FinancialInstrumentClosedVersion1 (3419.5b), RationalExchangeRateObservationClosedVersion1 (1472.3b), ChartOfAccountsNodeClosedVersion1 (3452.3b), LedgerJournalEntryClosedVersion1 (5674.1b), LedgerJournalLineClosedVersion1 (5021.0b), FinancialContractClosedVersion1 (36787.7b), ScheduledCashFlowLegClosedVersion1 (1608.7b), StandaloneAppointmentClosedVersion1 (39163.8b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T6_DualTowerHlcSyncEngine` | `L1_CellTowerAppliance` | `—` | Unprivileged Operational User | `DualTowerHlcReplicationFrameClosed (68179.6b)` | `DualTowerHlcReplicationFrameClosed (68179.6b), SynchronizationConflictReviewEntryClosed (150593.0b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T7_ReferenceClockAndZoneAuthority` | `L1_CellTowerAppliance` | `—` | Unprivileged Time Authority | `ReferenceClockAndTimeZoneContract (571.2b)` | `ReferenceClockAndTimeZoneContract (571.2b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `T8_TemporalTimelineIndex` | `L1_CellTowerAppliance` | `—` | Unprivileged Timeline Index | `ReferenceClockAndTimeZoneContract (571.2b), TemporalWindowQueryContract (556.8b), ResolvedCalendarWindowItemClosed (44584.5b), TemporalCommitmentEnvelopeClosed (44550.3b)` | `TemporalWindowQueryContract (556.8b), ResolvedCalendarWindowItemClosed (44584.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
| `V1_EncryptedSecretVaultDaemon` | `L1_SecurityAndPkiVault` | `—` | Isolated Vault Daemon Socket | `VaultReleaseCommandPacket (7.0b)` | `ComputeLeaseProvisionPacket (2104.5b), DirectMtlsWorkloadHydrationClosed (81920.0b), VaultSealedSecretEnvelopeClosed (66786.0b)` | `OfflineAgePqPrivateKey, PodServerOnlyIssuerKey, RootCaSigningPrivateKey` |
| `V2_ConstrainedPodLeafPkiDaemon` | `L1_SecurityAndPkiVault` | `—` | Isolated Constrained PKI Socket | `PodPublicPkcs10CsrPacket (1056.0b)` | `PodCsrLeaseIpCheckPacket (33.0b), SignedCaFalseServerAuthLeafPacket (20.5b)` | `MasterRunpodApiKey, OfflineAgePqPrivateKey, RcloneEncryptedArchiveToken, RootCaSigningPrivateKey, ServerAtRestVaultKey, WorkloadRuntimeSecrets` |
