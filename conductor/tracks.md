# Project Tracks

## [x] Track: research_artifact_registry_readiness_20260721 (archived)

[Specification and plan](./archive/research_artifact_registry_readiness_20260721/)

- [x] **Track: Citation and Zenodo mirroring** (archived)
Track ID: `citation_zenodo_mirroring_20260714`
*Link: [./archive/citation_zenodo_mirroring_20260714/](./archive/citation_zenodo_mirroring_20260714/)*

- [x] **Track: spaCy 4 compatibility spike**
Track ID: `spacy4_compatibility_spike_20260714`
*Link: [./tracks/spacy4_compatibility_spike_20260714/](./tracks/spacy4_compatibility_spike_20260714/)*

This file tracks all major tracks for the project. Each track has its own detailed plan in its respective folder.

## Execution Order for Jules

Tracks should be executed in **phase order** (I → II → III → IV → V → VI → VII), with parallelization nodes processed concurrently within each phase:

```
Phase I (Complete — 1-9): Core Pipeline & Integrations
  ├─ 1 (Env Setup) ──► 2 (External Repos) ──► 3 (Māori Guard)
  │                     ├─► 4 (Ingestion) ──► 6 (Storage/Search) ──► 7 (API)
  │                     └─► 5 (Semantic) ────┘                       ├─► 8 (HF Datasets)
  │                                                                  └─► 9 (Zenodo)
  └─ 24 (Multi-Git Mirroring) [runs after 23]

Phase II (In Progress — 10-23): Ontology + Features + Quality
  ├─ Ontology: 10 (Deontic) → 11 (Temporal) → 12 (Entity)
  │             → 13 (Argument) → 14 (AKN v3) → 15 (PROV-O)
  │             → 16 (FOAF/SIOC) → 17 (Wikidata) → 18 (Voting)
  ├─ Fine-Tuning: 20 (Models) → 21 (Architectures) → 22 (Isaacus)
  └─ Quality: 19 (Observability) ──► 23 (Tooling)

Phase III (Planned — 25-37): Ontology + Analytics + Publication
  ├─ Discovery: 25 (Coverage Audit) → 26 (Standards) + 28 (Discovery)
  ├─ Mapping:   27 (RaC Bridge) + 29 (Mapping KG) → 30 (Inference)
  ├─ Ontology:  31 (NZ Ontologies)
  ├─ Analytics: 32 (Corpus Stats) → 33 (Graph/Vector)
  ├─ Protocol:  34 (Publication Protocol)
  └─ Delivery:  35 (Artifacts) → 36 (HF Site) → 37 (Manuscript)

Phase IV (Planned — 38-44): Infrastructure + Automation + Security
  ├─ Quality:   38 (Container) → 39 (Governance) → 40 (Dependency Security)
  └─ Security:  41 (SAST) → 42 (Perf Regression) → 43 (Agentic) → 44 (Data Quality)

Phase V (Planned — 45-46): Release Engineering + Production Maturity
  ├─ 45 (Release Engineering) ──► HF/Zenodo/OSF/PyPI auto-publish
  │   [depends on 8, 9, 24, 36]
  └─ 46 (Production Hardening) ──► API v1/v2, env separation, migration, load test
      [depends on 7, 23, 38, 44]

Phase VI (Planned — 47-50): Cross-Platform + DX + Docs + Compliance
  ├─ 47 (Cross-Platform CI) ──► multi-OS matrix, binary builds
  │   [depends on 1, 23, 38]
  ├─ 48 (Client SDK) ──► Python client, shell completion, Docker Compose
  │   [depends on 7, 38, 46]
  ├─ 49 (Docs Site) ──► MkDocs, API ref, user guides, tutorials, runbook
  │   [depends on 7, 23, 39, 45, 46, 47, 48]
  └─ 50 (Compliance) ──► WCAG 2.1 AA, Privacy Act, a11y CI
      [depends on 36, 44, 46]

Phase VII (Planned — 51-52): Security & Observability
  ├─ 51 (API Security) ──► API key auth, key lifecycle, scopes, audit log
  │   [depends on 7, 45, 46]
  └─ 52 (Observability) ──► JSON logging, RFC 7807 errors, request tracing, metrics, graceful degradation
      [depends on 19, 46, 51]

Phase VIII (Archived — 58-62, 68, 70-73; Completed — 63): Runtime Modernization
  ├─ 58 (LangGraph Eval) [archived] ──► deterministic legal workflow orchestration decision record
  │   [depends on 43, 52, 55, 57]
  ├─ 60 (LanceDB Hardening) ──► 62 (Issue mirror and project fields)
  │   [depends on 6, 22, 33, 44, 52]
  ├─ 61 (Unstructured Adapter) ──► opt-in messy-document fallback
  │   [depends on 4, 23, 44, 55]
  ├─ 62 (vLLM Eval) ──► optional local generation runtime and OpenAI-compatible serving
  │   [depends on 20, 21, 22, 38, 46, 53]
  ├─ 63 (nlprule Eval) ──► grammar and rule-matching evaluation with spaCy fallback
  │   [depends on 3, 10, 13, 23, 55]
  ├─ 68 (Mojo Umbrella) [deferred/archived] ──► 70 (Readiness Audit) [archived]
  ├─ 70 (Readiness Audit) [archived] ──► 71 (Linux CI Sandbox) [archived]
  ├─ 70 (Readiness Audit) [archived] ──► 72 (Hotspot Benchmark)
  └─ 70 + 71 + 72 ──► 73 (Optional Acceleration)

Phase IX (Complete — 69): GitHub Project Synchronization
  └─ 69 (GitHub Project Sync) [historical issue/project synchronization track]

Phase XIII (In Progress — 93-98): HathiTrust-NZ / FOI extraction programme
  └─ 93–97 (archive evidence gates) + 98 (global FOI jurisdiction extraction)

Phase XIV (Complete — 99): Optional Governance Orchestration
  └─ 99 (Haystack) ──► typed DAG / extractive audit / local eval / onshore deploy
      [depends on 15, 58, 60; optional extra only]

Phase XV (Planned — 100-105): Adoption, Jurisdiction Profiles & Bleeding-Edge
  ├─ 100 (Adopter DX) ──► slim install + honest quickstart
  ├─ 101 (Coverage/Auth) ──► framework coverage + auth/env honesty
  ├─ 102 (Evidence gate) ──► coordinates #132/#133/#144 / Tracks 93-98
  ├─ 103 (Jurisdiction profiles) ──► YAML profiles + schema generalization
  │     [depends on 98; extends #144/#143]
  ├─ 104 (CI tiering) ──► PR fast lane + publish honesty
  └─ 105 (Bleeding-edge SOTA) ──► constrained decoding / GraphRAG / MCP / eval
        [optional extras only; respects Track 99 boundary]
```

## [x] Track 1: Initialize Workspace Environment & Quality Tooling (archived) [b65c685]
*Link: [./conductor/tracks/archive/track1_env_setup_20260609/](./conductor/tracks/archive/track1_env_setup_20260609/)*
- **Dependencies**: None
- **Parallelization Node**: Core Setup Orchestration

## [x] Track 2: Configure External Integrations & Data Sovereignty Registry (archived) [b65c685]
*Link: [./conductor/tracks/archive/track2_external_repos_20260609/](./conductor/tracks/archive/track2_external_repos_20260609/)*
- **Dependencies**: Track 1
- **Parallelization Node**: Integration Registry

## [x] Track 3: Implement Māori Language Guard (archived) [b65c685]
*Link: [./conductor/tracks/archive/track3_maori_guard_20260609/](./conductor/tracks/archive/track3_maori_guard_20260609/)*
- **Dependencies**: Track 1
- **Parallelization Node**: Linguistic Guard (Can run in parallel with Track 2)

## [x] Track 4: Build Versioned Universal Ingestion Engine & Schema Emitters (v1 & v2) (archived) [b65c685]
*Link: [./conductor/tracks/archive/track4_syntactic_layer_20260609/](./conductor/tracks/archive/track4_syntactic_layer_20260609/)*
- **Dependencies**: Track 3
- **Parallelization Node**: Ingestion, Dynamic Registry, and Versioned Schema Emitters

## [x] Track 5: Integrate Semantic Layer & Quantized Embeddings (archived) [b65c685]
*Link: [./conductor/tracks/archive/track5_semantic_layer_20260609/](./conductor/tracks/archive/track5_semantic_layer_20260609/)*
- **Dependencies**: Track 3
- **Parallelization Node**: Deep Learning Core

## [x] Track 6: Standardize Output Schema & LanceDB Vector Engine (archived) [b65c685]
*Link: [./conductor/tracks/archive/track6_storage_search_20260609/](./conductor/tracks/archive/track6_storage_search_20260609/)*
- **Dependencies**: Track 4, Track 5
- **Parallelization Node**: Storage Engine

## [x] Track 7: Design Downstream API & Multi-Agent Verification (archived) [b65c685]
*Link: [./conductor/tracks/archive/track7_downstream_integration_20260609/](./conductor/tracks/archive/track7_downstream_integration_20260609/)*
- **Dependencies**: Track 6, Track 2
- **Parallelization Node**: Downstream FFI & Graph Links

## [x] Track 8: Deploy Hugging Face Datasets & Interactive Visualization Spaces (archived) [6ee0627]
*Link: [./conductor/tracks/archive/track8_huggingface_20260612/](./conductor/tracks/archive/track8_huggingface_20260612/)*
- **Dependencies**: Track 7
- **Parallelization Node**: Hugging Face Hub Integration

## [x] Track 9: Establish Citable Zenodo Archives & Release Workflows (archived) [6ee0627]
*Link: [./conductor/tracks/archive/track9_zenodo_20260609/](./conductor/tracks/archive/track9_zenodo_20260609/)*
- **Dependencies**: Track 8
- **Parallelization Node**: Zenodo API Deposit Registry



---

## Phase II — Ontology & NLP Feature Expansion

---

## [x] Track 10: Extract Deontic Modality & Legal Effect (archived)
*Link: [./conductor/tracks/archive/track10_deontic_modality_20260613/](./conductor/tracks/archive/track10_deontic_modality_20260613/)*
- **Dependencies**: Track 4, Track 5
- **Parallelization Node**: Legal Effect Analysis
- **Why**: Core requirement for corpus-law-nz — "must/shall/may/must not" binding obligation detection. LKIF ontology categories.

## [x] Track 11: Temporal Expression Extraction & Time Ontology (archived)
*Link: [./conductor/tracks/archive/track11_temporal_ontology_20260613/](./conductor/tracks/archive/track11_temporal_ontology_20260613/)*
- **Dependencies**: Track 4, Track 5
- **Parallelization Node**: Temporal Analysis
- **Why**: Extract dates, deadlines, effective periods from legislation. TimeML/OWL-Time inspired.

## [x] Track 12: Named Entity Resolution & Wikidata Linking (archived)
*Link: [./conductor/tracks/archive/track12_entity_linking_20260613/](./conductor/tracks/archive/track12_entity_linking_20260613/)*
- **Dependencies**: Track 5
- **Parallelization Node**: Knowledge Base Integration
- **Why**: Link MPs, parties, electorates to Wikidata QIDs. Essential for corpus-nz-hansard speaker mapping.

## [x] Track 13: Argument Mining & Policy Stance Detection (archived)
*Link: [./conductor/tracks/archive/track13_argument_stance_20260613/](./conductor/tracks/archive/track13_argument_stance_20260613/)*
- **Dependencies**: Track 5, Track 7
- **Parallelization Node**: Discourse Analysis
- **Why**: Detect Hansard argument components, support/attack relations, issue links, and pro/con/neutral policy stances while keeping gold-label and held-out model gates explicit.

## [x] Track 14: Akoma-Ntoso v3 Schema Compliance & Enrichment (archived)
*Link: [./conductor/tracks/archive/track14_akoma_ntoso_v3_20260613/](./conductor/tracks/archive/track14_akoma_ntoso_v3_20260613/)*
- **Dependencies**: Track 4
- **Parallelization Node**: Schema Standards Compliance
- **Why**: Full OASIS AKN v3 compliance — FRBR hierarchy, all document types, TLCEvent metadata.

## [x] Track 15: PROV-O Provenance Ontology for Pipeline Traces (archived)
*Link: [./conductor/tracks/archive/track15_prov_o_provenance_20260613/](./conductor/tracks/archive/track15_prov_o_provenance_20260613/)*
- **Dependencies**: Track 6, Track 9
- **Parallelization Node**: Provenance & Reproducibility
- **Why**: Track pipeline version, model params, timestamps per run. W3C PROV-O JSON-LD sidecar files.

## [x] Track 16: FOAF & SIOC Ontologies for Parliamentary Discourse (archived)
*Link: [./conductor/tracks/archive/track16_faaf_sioc_discourse_20260613/](./conductor/tracks/archive/track16_faaf_sioc_discourse_20260613/)*
- **Dependencies**: Track 7, Track 12
- **Parallelization Node**: Semantic Web & Discourse
- **Why**: MP FOAF profiles, SIOC debate threading, RDF/Turtle export for linked data consumption.

## [x] Track 17: Wikidata NZ Ontology Integration (archived)
*Link: [./conductor/tracks/archive/track17_wikidata_integration_20260613/](./conductor/tracks/archive/track17_wikidata_integration_20260613/)*
- **Dependencies**: Track 12
- **Parallelization Node**: Knowledge Graph
- **Why**: OWL mapping of NZ legal concepts to Wikidata QIDs. Federated SPARQL queries.

## [x] Track 18: Voting Record Analysis & Amendment Tracking (archived)
*Link: [./conductor/tracks/archive/track18_voting_amendments_20260613/](./conductor/tracks/archive/track18_voting_amendments_20260613/)*
- **Dependencies**: Track 4, Track 7
- **Parallelization Node**: Parliamentary Analytics
- **Why**: Parse divisions, aye/nay votes, bill version diffs, amendment lifecycle.

## [x] Track 19: OpenTelemetry Observability & Performance Benchmarks (archived)
*Link: [./conductor/tracks/archive/track19_observability_benchmarks_20260613/](./conductor/tracks/archive/track19_observability_benchmarks_20260613/)*
- **Dependencies**: Track 1, Track 6
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Complete the tech-stack observability layer. The repo-side OTel spans, profiling wrappers, and CI benchmark gates are complete; the incomplete 1 GiB profiling pass is now a roadmap note rather than a separate track.

## [x] Track 20: NZ Legal NLP Model Fine-Tuning Pipeline (archived)
*Link: [./conductor/archive/track20_legal_finetuning_20260613/](./conductor/archive/track20_legal_finetuning_20260613/)*
- **Dependencies**: Track 5, Track 6
- **Parallelization Node**: Model Fine-Tuning & Domain Adaptation
- **Why**: Fine-tune SOTA open legal NLP models and general-purpose models on NZ legislative and Hansard corpora. Repo-side training data prep, metrics, job specs, dry-run CLI evidence, dependency declarations, bounded CPU smoke training, and external gate manifests are complete.

## [x] Track 21: Bleeding-Edge Architecture Exploration (archived)
*Link: [./conductor/archive/track21_bleeding_edge_architectures_20260613/](./conductor/archive/track21_bleeding_edge_architectures_20260613/)*
- **Dependencies**: Track 20
- **Parallelization Node**: Advanced Architecture Research
- **Why**: Evaluate bleeding-edge model architectures for NZ legal NLP, including MoR, TTT-Linear/RNN, Mamba-3/SSD, DiffusionGemma, SambaY, MiMo-V2.5, DeVestral, TiRex, and newer 2026 architectures.

## [x] Track 22: Isaacus Legal NLP Ecosystem Integration (archived)
*Link: [./conductor/archive/track22_isaacus_integration_20260613/](./conductor/archive/track22_isaacus_integration_20260613/)*
- **Dependencies**: Track 20, Track 5
- **Parallelization Node**: Legal Knowledge Integration
- **Why**: Integrate the Isaacus legal NLP ecosystem with offline manifests, AU-to-NZ transfer scaffolding, NZ-MLEB fixtures, and fail-closed external gates.

## [x] Track 23: Quality Tooling & Testing Infrastructure Overhaul (archived)
*Link: [./conductor/archive/track23_quality_infrastructure_20260613/](./conductor/archive/track23_quality_infrastructure_20260613/)*
- **Dependencies**: Track 1
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Complete the testing and quality tooling stack, including strict linting, strict typing, profiling, coverage gates, smoke/E2E/integration tests, and evidence-backed validation.

## [x] Track 24: Multi-Git and Multi-Archive Mirroring Setup (archived)
*Link: [./conductor/archive/multi_git_archive_mirroring_20260614/](./conductor/archive/multi_git_archive_mirroring_20260614/)*
- **Dependencies**: Track 23
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Establish multi-git and multi-archive mirroring setup to prevent single-point-of-failure repository or dataset takedowns.

---

## Phase III - Ontology, Rules-as-Code, Analytics, and Publication Expansion

---

## [x] Track 25: Ontology Coverage Audit for Existing Systems (archived)
*Link: [./conductor/archive/track25_ontology_coverage_audit_20260625/](./conductor/archive/track25_ontology_coverage_audit_20260625/)*
- **Dependencies**: Tracks 10-18, 22
- **Parallelization Node**: Ontology Discovery & Gap Analysis
- **Why**: Identify the ontology or ontology set behind each partly implemented system, compare current implementation coverage, and record explicit blockers.

## [x] Track 26: Legislative and Parliamentary Ontology Standards Expansion (archived)
*Link: [./conductor/archive/track26_ontology_standards_expansion_20260625/](./conductor/archive/track26_ontology_standards_expansion_20260625/)*
- **Dependencies**: Track 25
- **Parallelization Node**: Standards Implementation
- **Why**: Add structured support for the missing ontology standards needed for legal linked data, parliamentary linked data, and rules-as-code tooling.

## [x] Track 27: Rules-as-Code Semantic Bridge (archived)
*Link: [./conductor/archive/track27_rules_as_code_semantic_bridge_20260625/](./conductor/archive/track27_rules_as_code_semantic_bridge_20260625/)*
- **Dependencies**: Tracks 25-26
- **Parallelization Node**: Rules-as-Code Bridge
- **Why**: Expose a rules-as-code intermediate representation linking legal source provisions to OpenFisca/PolicyEngine entities, variables, formulas, parameters, periods, and provenance.

## [x] Track 28: Ontology Discovery and Intake (archived)
*Link: [./conductor/tracks/archive/track28_ontology_discovery_intake_20260625/](./conductor/tracks/archive/track28_ontology_discovery_intake_20260625/)*
- **Dependencies**: Track 25
- **Parallelization Node**: Standards Discovery
- **Why**: Search for additional relevant legislative, parliamentary, legal, semantic-web, and rules-as-code ontologies and incorporate candidates with provenance and implementation criteria.

## [x] Track 29: Ontology Mapping Knowledge Graph (archived)
*Link: [./conductor/tracks/archive/track29_ontology_mapping_kg_20260625/](./conductor/tracks/archive/track29_ontology_mapping_kg_20260625/)*
- **Dependencies**: Tracks 25-28
- **Parallelization Node**: Ontology Alignment & Visualization
- **Why**: Leverage explicit mappings between ontologies and build them into the system for reasoning, inspection, and knowledge-graph visualization.

## [x] Track 30: Ontology Mapping Inference (archived)
*Link: [./conductor/tracks/archive/track30_ontology_mapping_inference_20260625/](./conductor/tracks/archive/track30_ontology_mapping_inference_20260625/)*
- **Dependencies**: Track 29
- **Parallelization Node**: Mapping Inference
- **Why**: Infer remaining ontology mappings using triangulation, direct matching, fuzzy matching, structural inference, embedding similarity, and LLM-assisted interpretation with reviewable evidence.

## [x] Track 31: New Zealand Data-Driven Ontologies (archived)
*Link: [./conductor/tracks/archive/track31_nz_data_driven_ontologies_20260625/](./conductor/tracks/archive/track31_nz_data_driven_ontologies_20260625/)*
- **Dependencies**: Tracks 25-30
- **Parallelization Node**: NZ Ontology Induction
- **Why**: Induce New Zealand-specific ontology candidates for legal, parliamentary, policy, rules-as-code, graph, vector, and publication applications.

## [x] Track 32: Whole-Corpus Descriptive Statistics (archived)
*Link: [./conductor/tracks/archive/track32_corpus_descriptive_statistics_20260625/](./conductor/tracks/archive/track32_corpus_descriptive_statistics_20260625/)*
- **Dependencies**: Tracks 25-31
- **Parallelization Node**: Corpus Analytics
- **Why**: Produce deterministic corpus-level descriptive statistics, coverage tables, blocker manifests, and publication-ready summaries from supplied PipelineRecord Parquet or local fixtures.

## [x] Track 33: Graph, Vector, and Network Analysis (archived)
*Link: [./conductor/tracks/archive/track33_graph_vector_network_analysis_20260625/](./conductor/tracks/archive/track33_graph_vector_network_analysis_20260625/)*
- **Dependencies**: Tracks 17, 29, 31-32
- **Parallelization Node**: Graph and Embedding Analytics
- **Why**: Analyse the knowledge graph, vector spaces, network structure, ontology links, and graph/vector relationships across the corpus.

## [x] Track 34: Standards-Based Publication Protocol (archived)
*Link: [./conductor/tracks/archive/track34_publication_protocol_20260625/](./conductor/tracks/archive/track34_publication_protocol_20260625/)*
- **Dependencies**: Tracks 24-33
- **Parallelization Node**: Publication Protocol
- **Why**: Document a publication-ready, standards-based protocol covering what the repo has achieved and what remains planned.

## [x] Track 35: Analysis Artifact Execution and Figure Production (archived)
*Link: [./conductor/tracks/archive/track35_analysis_artifact_execution_20260625/](./conductor/tracks/archive/track35_analysis_artifact_execution_20260625/)*
- **Dependencies**: Tracks 32-34
- **Parallelization Node**: Reproducible Artifact Production
- **Why**: Ensure analyses are executed and tables, figures, conceptual diagrams, workflow diagrams, and network diagrams are produced.

## [x] Track 36: Hugging Face Exploration Site (archived)
  *Link: [./conductor/tracks/archive/track36_huggingface_exploration_site_20260625/](./conductor/tracks/archive/track36_huggingface_exploration_site_20260625/)*
- **Dependencies**: Tracks 8, 32-35
- **Parallelization Node**: Public Exploration Interface
- **Why**: Create a Hugging Face Space where ontology, corpus, graph, vector, and publication artefacts can be explored interactively.

## [x] Track 37: Publication Manuscript and Review Agents (archived)
  *Link: [./conductor/tracks/archive/track37_publication_manuscript_review_20260625/](./conductor/tracks/archive/track37_publication_manuscript_review_20260625/)*
- **Dependencies**: Tracks 34-36
- **Parallelization Node**: Manuscript and Review Automation
- **Why**: Create the arXiv-ready manuscript skeleton, supplements, figures, tables, and review-agent loops that score and refine the submission until every aspect exceeds 95/100.

---

## Phase IV — Infrastructure, Automation & Quality Hardening

---

## [x] Track 38: Containerization & Reproducible Execution
*Link: [./conductor/tracks/track38_containerization_20260626/](./conductor/tracks/track38_containerization_20260626/)*
- **Dependencies**: Track 1, Track 23
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Docker multi-stage builds, .devcontainer for Codespaces/VS Code, docker-compose for local service deps. Makes pipeline portable and CI-reproducible.

## [x] Track 39: Repository Governance & Contribution Framework
*Link: [./conductor/tracks/track39_governance_contributing_20260626/](./conductor/tracks/track39_governance_contributing_20260626/)*
- **Dependencies**: Track 1
- **Parallelization Node**: Infrastructure & Quality
- **Why**: CONTRIBUTING.md, CODEOWNERS, issue/PR templates, stale-bot, commit message linting, release drafter.

## [x] Track 40: Dependency Automation & Supply Chain Security
*Link: [./conductor/tracks/track40_dependency_supplychain_20260626/](./conductor/tracks/track40_dependency_supplychain_20260626/)*
- **Dependencies**: Track 1
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Dependabot/Renovate for automated updates, pip-audit vulnerability scanning, CycloneDX SBOM generation for supply chain transparency.

## [x] Track 41: SAST, Secrets Detection & Security Hardening
*Link: [./conductor/tracks/track41_sast_security_20260626/](./conductor/tracks/track41_sast_security_20260626/)*
- **Dependencies**: Track 1
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Bandit + OpenGrep SAST scanning (Semgrep replaced; migration qualification tracked separately), detect-secrets pre-commit hook, security disclosure policy. Catches security issues before production.

## [x] Track 42: Performance Regression CI & Benchmark Baselines (archived)
*Link: [./conductor/tracks/archive/track42_performance_regression_20260626/](./conductor/tracks/archive/track42_performance_regression_20260626/)*
- **Dependencies**: Track 19
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Store benchmark baselines in git, compare PR benchmarks against baselines, fail on >10% regression. Auto-update baselines on master merge.

## [x] Track 43: Agentic Automation & Multi-Agent Orchestration
*Link: [./conductor/tracks/track43_agentic_automation_20260626/](./conductor/tracks/track43_agentic_automation_20260626/)*
- **Dependencies**: Track 1, Track 23
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Claude Code subagents for PR review + auto-fix CI, Google Jules GPU task dispatch, LLM-as-judge evaluation, conductor advancement automation, self-healing CI.

## [x] Track 44: Data Quality & Pipeline Monitoring (archived)
*Link: [./conductor/tracks/archive/track44_data_quality_monitoring_20260626/](./conductor/tracks/archive/track44_data_quality_monitoring_20260626/)*
- **Dependencies**: Track 6, Track 19
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Input schema validation, data drift detection, per-record quality metrics, pipeline health dashboard, automated degradation alerts.

---

## Phase V — Release Engineering & Production Maturity

---

## [x] Track 45: Release Engineering & Automated Publishing
*Link: [./conductor/tracks/track45_release_engineering_20260626/](./conductor/tracks/track45_release_engineering_20260626/)*
- **Dependencies**: Tracks 8, 9, 24, 36
- **Parallelization Node**: CI/CD Automation
- **Why**: Semantic versioning from conventional commits, auto-changelog, CI/CD auto-publish to HF datasets/spaces, Zenodo DOIs, OSF archives, and PyPI. Closes the gap between manual CLI publishing and fully automated release pipeline.

## [x] Track 46: Production Hardening & API Maturity
*Link: [./conductor/tracks/track46_production_hardening_20260626/](./conductor/tracks/track46_production_hardening_20260626/)*
- **Dependencies**: Tracks 7, 23, 38, 44
- **Parallelization Node**: Infrastructure & Quality
- **Why**: Transitions the project from alpha/beta research prototype to mature production system: API versioning (v1/v2), dev/staging/prod environments, database migrations, load/stress testing, feature flags, health endpoints, rate limiting, runbook.

---

## Phase VI — Cross-Platform, Developer Experience, Documentation & Compliance

---

## [x] Track 47: Cross-Platform CI Matrix & Binary Distribution (archived)
*Link: [./conductor/tracks/archive/track47_cross_platform_ci_20260626/](./conductor/tracks/archive/track47_cross_platform_ci_20260626/)*
- **Dependencies**: Tracks 1, 23, 38
- **Parallelization Node**: CI/CD Automation
- **Why**: Current CI only runs on ubuntu-latest. Mature products test on all three target platforms (Windows, macOS, Linux). Adds binary distribution for users who cannot run pixi or Docker.

## [x] Track 48: API Client SDK & Developer Tooling
*Link: [./conductor/tracks/track48_client_sdk_tooling_20260626/](./conductor/tracks/track48_client_sdk_tooling_20260626/)*
- **Dependencies**: Tracks 7, 38, 46
- **Parallelization Node**: Developer Experience
- **Why**: Build a first-class Python client SDK wrapping the FastAPI server, CLI shell completion, Docker Compose local dev stack, and 5-minute quickstart guide for API consumers.

## [x] Track 49: Documentation Site & Knowledge Base (archived)
*Link: [./conductor/tracks/archive/track49_documentation_site_20260626/](./conductor/tracks/archive/track49_documentation_site_20260626/)*
- **Dependencies**: Tracks 7, 23, 39, 45, 46, 47, 48
- **Parallelization Node**: Developer Experience
- **Why**: Create a dedicated MkDocs/ReadTheDocs site with auto-generated API reference, user guides (ingestion, ontology, search, publishing), architecture docs, Jupyter tutorial notebooks, and operations runbook. Every mature product needs searchable, versioned, auto-generated documentation.

## [x] Track 50: Public Sector Compliance & Accessibility (archived)
*Link: [./conductor/tracks/archive/track50_compliance_accessibility_20260626/](./conductor/tracks/archive/track50_compliance_accessibility_20260626/)*
- **Dependencies**: Tracks 36, 44, 46
- **Parallelization Node**: Compliance & Governance
- **Why**: Ensure the public-facing Gradio Space meets NZ Web Accessibility Standard (WCAG 2.1 AA) and NZ Privacy Act 2020 data governance requirements. A mature government-adjacent product must be accessible and privacy-compliant by default.

---

## Phase VII — Security & Observability

---

## [x] Track 51: API Security & Authentication
*Link: [./conductor/tracks/track51_api_security_20260626/](./conductor/tracks/track51_api_security_20260626/)*
- **Dependencies**: Tracks 7, 45, 46
- **Parallelization Node**: Security & Observability
- **Why**: Add API key authentication, scope-based authorization, key lifecycle management, audit logging, and security headers to the FastAPI server. Zero auth is the single biggest security gap for any production deployment.

## [x] Track 52: Observability & Error Standardization (archived)
*Link: [./conductor/tracks/archive/track52_observability_20260626/](./conductor/tracks/archive/track52_observability_20260626/)*
- **Dependencies**: Tracks 19, 46, 51
- **Parallelization Node**: Security & Observability
- **Why**: Implement structured JSON logging, RFC 7807 standardized error responses, request ID tracing, Prometheus metrics, graceful model degradation, and ops documentation. Makes the API fully observable and resilient in production.

---

## [x] Track 53: NZ Legal Model Evaluation and Selection (archived)
*Link: [./conductor/tracks/archive/track53_legal_model_evaluation_20260629/](./conductor/tracks/archive/track53_legal_model_evaluation_20260629/)*
- **Dependencies**: Track 20, Track 22, Track 13
- **Parallelization Node**: Model Evaluation and Selection
- **Why**: Compare `isaacus/emubert`, `nlpaueb/legal-bert-base-uncased`, `Equall/Saul-7B-Instruct-v1`, `isaacus/open-australian-legal-llm`, and Kanon-style retrieval candidates for NZ legal NLP model selection and follow-up fine-tuning.

## [x] Track 54: Axiom Foundation Interoperability (archived)
*Link: [./conductor/tracks/archive/track54_axiom_foundation_interop_20260629/](./conductor/tracks/archive/track54_axiom_foundation_interop_20260629/)*
- **Dependencies**: Tracks 18, 22, 27
- **Parallelization Node**: External Legal Source and Rules-as-Code Interoperability
- **Why**: Capture selective Axiom Foundation integration as repo-side source-section metadata, source hash staleness checks, RuleSpec identity bridge, bill/Hansard linkage scaffolding, and explicit documentation of which Axiom repositories should be used as code, design reference, future ideas, or historical context.

## [x] Track 55: Broad Legislation Extraction Framework (archived)
*Link: [./conductor/tracks/archive/track55_broad_legislation_extraction_framework_20260630/](./conductor/tracks/archive/track55_broad_legislation_extraction_framework_20260630/)*
- **Dependencies**: Tracks 4, 10, 11, 14, 15, 18, 26, 27, 54
- **Parallelization Node**: Source-Grounded Legislative Extraction
- **Why**: Promote rules-as-code from a standalone bridge into one output family of a broader source-grounded extraction system covering definitions, obligations, powers, conditions, exceptions, dates, entities, amendments, commencement, repeal, penalties, delegations, review rights, and traceable manifests.

## [x] Track 56: Rust-Accelerated Extraction Runtime (archived)
*Link: [./conductor/tracks/archive/track56_rust_accelerated_extraction_runtime_20260630/](./conductor/tracks/archive/track56_rust_accelerated_extraction_runtime_20260630/)*
- **Dependencies**: Tracks 21, 23, 42, 55
- **Parallelization Node**: Performance and Runtime Modernization
- **Why**: Evaluate Pydantic-core, msgspec, orjson, Polars/Arrow, Rust tokenizers, and possible PyO3/maturin extensions for extraction performance while keeping the Python API and downstream export schemas stable.

## [x] Track 58: LangGraph Agent Workflow Orchestration Evaluation (archived)
*Link: [./conductor/archive/track58_langgraph_orchestration_eval_20260701/](./conductor/archive/track58_langgraph_orchestration_eval_20260701/)*
- **Dependencies**: Tracks 43, 52, 55, 57
- **Parallelization Node**: Agentic Orchestration
- **Why**: Evaluate LangGraph only for durable, inspectable, human-in-the-loop legal NLP workflows while keeping deterministic pipelines and Python fallback paths as the default.

---

## Phase VIII — Runtime Modernization

---

## [x] Track 59: Polars-Native Corpus Pipeline Substitution (archived)
*Link: [./conductor/archive/track59_polars_native_pipeline_20260701/](./conductor/archive/track59_polars_native_pipeline_20260701/)*
- **Dependencies**: Tracks 6, 23, 32, 55, 56
- **Parallelization Node**: Runtime Modernization
- **Why**: Shift the hottest corpus-browser dataframe paths to Polars while keeping the public Gradio/pandas boundary stable. This records the Polars core, benchmark boundary, and decision on which surfaces remain hybrid.

## [x] Track 60: LanceDB Retrieval Runtime Hardening (archived)
*Link: [./conductor/archive/track60_lancedb_retrieval_runtime_20260701/](./conductor/archive/track60_lancedb_retrieval_runtime_20260701/)*
- **Dependencies**: Tracks 6, 22, 33, 44, 52
- **Parallelization Node**: Vector Retrieval and Local Search
- **Why**: Harden LanceDB as the default local vector retrieval runtime, document the supported lifecycle, and record explicit substitution criteria for alternative vector stores.

## [x] Track 61: Unstructured Ingestion Adapter Evaluation (archived)
*Link: [./conductor/archive/track61_unstructured_ingestion_adapter_20260701/](./conductor/archive/track61_unstructured_ingestion_adapter_20260701/)*
- **Dependencies**: Track 4, Track 23, Track 44, Track 55
- **Parallelization Node**: Document Ingestion Modernization
- **Why**: Evaluate Unstructured as an opt-in fallback for messy document partitioning without replacing the canonical legislative source parsers. The repo needs a clear adapter boundary, provenance preservation, and a packaging/documentation guardrail.

## [x] Track 62: vLLM Local Inference Runtime Evaluation (archived)
*Link: [./conductor/archive/track62_vllm_local_inference_runtime_20260701/](./conductor/archive/track62_vllm_local_inference_runtime_20260701/)*
- **Dependencies**: Tracks 20, 21, 22, 38, 46, 53
- **Parallelization Node**: Local Model Serving
- **Why**: Evaluate vLLM as an optional high-throughput local generation runtime and OpenAI-compatible serving layer for legal NLP, while keeping Python fallback behavior canonical.

## [x] Track 63: nlprule Grammar and Rule Matching Evaluation
*Link: [./conductor/tracks/track63_nlprule_grammar_matching_eval_20260701/](./conductor/tracks/track63_nlprule_grammar_matching_eval_20260701/)*
- **Dependencies**: Tracks 3, 10, 13, 23, 55
- **Parallelization Node**: Rust-Backed Rule Matching
- **Why**: Evaluate nlprule-style grammar and rule matching for legal drafting quality checks and extraction cues while preserving spaCy alignment.

## [x] Track 70: Mojo Readiness Audit (archived)
*Link: [./conductor/tracks/archive/track70_mojo_readiness_audit_20260702/](./conductor/tracks/archive/track70_mojo_readiness_audit_20260702/)*
- **Dependencies**: Tracks 21, 23, 42, 56, 67, 68
- **Parallelization Node**: Mojo Toolchain Readiness
- **Why**: Verify OS support, packaging, licensing, GitHub Actions install path, Pixi/uv compatibility, and candidate kernel shortlist before any runtime code changes. The readiness audit is complete and the historical record now lives in the archive tree.

## [x] Track 71: Mojo Linux CI Sandbox (archived)
*Link: [./conductor/tracks/archive/track71_mojo_linux_ci_sandbox_20260702/](./conductor/tracks/archive/track71_mojo_linux_ci_sandbox_20260702/)*
- **Dependencies**: Track 70
- **Parallelization Node**: Optional Linux Runtime Sandbox
- **Why**: Add an optional Linux-only Mojo experiment sandbox and non-blocking CI path after readiness criteria pass, without touching production imports. The sandbox is complete and now lives in the archive tree.

---

## Phase IX — GitHub Project Synchronization

---

## [x] Track 69: GitHub Project and Conductor Issue Synchronization (archived)
*Link: [./conductor/tracks/archive/track69_github_project_sync_20260701/](./conductor/tracks/archive/track69_github_project_sync_20260701/)*
- **Dependencies**: Tracks 23, 39, 45, 57-68
- **Parallelization Node**: Repository Governance and Planning Operations
- **Why**: Keep the Conductor roadmap mirrored into GitHub issues and GitHub Projects with stable phase, status, dependency, and path metadata while preserving the completed track as a historical record.
---

## Phase X — NZ Legal/Hansard Evaluation and Fine-Tuning

---

## [x] Track 74: NZ Legal/Hansard Held-Out Evaluation Set (archived)
*Link: [./conductor/tracks/archive/track74_nz_legal_hansard_evaluation_set_20260704/](./conductor/tracks/archive/track74_nz_legal_hansard_evaluation_set_20260704/)*
- **Dependencies**: Tracks 13, 19, 20, 23, 53
- **Parallelization Node**: Model Evaluation Data Infrastructure
- **Why**: Create a held-out NZ legal/Hansard evaluation set with leakage controls, provenance, and stable metrics to gate model selection and future fine-tuning.

## [x] Track 75: NZ Legislation/Hansard Fine-Tuned Model (archived)
*Link: [./conductor/tracks/archive/track75_nz_legislation_hansard_finetuned_model_20260704/](./conductor/tracks/archive/track75_nz_legislation_hansard_finetuned_model_20260704/)*
- **Dependencies**: Tracks 74, 20, 53
- **Parallelization Node**: Model Fine-Tuning and Evaluation
- **Why**: Fine-tune a NZ legislation/Hansard model only after the held-out evaluation set establishes a defensible baseline and promotion threshold.

---

## Phase XI — Executable Rules-as-Code Completion

---

## [x] Track 78: RuleSpec Promotion Contract (archived)
*Link: [./conductor/archive/track78_rulespec_promotion_contract_20260705/](./conductor/archive/track78_rulespec_promotion_contract_20260705/)*
- **Dependencies**: Tracks 27, 54, 55, 76, 77
- **Parallelization Node**: Reviewed RuleSpec Handoff
- **Why**: Define the fail-closed review and handoff contract that turns NLP-generated RAC candidates into RuleSpec-ready artifacts without making this repo the executable rules runtime.

## [x] Track 79: PolicyEngine Executable Pilot (archived)
*Link: [./conductor/archive/track79_policyengine_executable_pilot_20260705/](./conductor/archive/track79_policyengine_executable_pilot_20260705/)*
- **Dependencies**: Tracks 7, 10, 11, 15, 20, 23, 27, 53, 74, 75, 77, 78
- **Parallelization Node**: PolicyEngine Runtime Pilot
- **Why**: Generate and execute the first reviewed PolicyEngine package from promoted NZ legislation handoff artifacts, proving the primary downstream runtime path.

## [x] Track 80: OpenFisca and Multi-Engine Parity (archived)
*Link: [./conductor/archive/track80_openfisca_multi_engine_parity_20260705/](./conductor/archive/track80_openfisca_multi_engine_parity_20260705/)*
- **Dependencies**: Tracks 46, 50, 52, 78, 79
- **Parallelization Node**: Multi-Engine Rules-as-Code Validation
- **Why**: Add OpenFisca export and deterministic parity reporting after the PolicyEngine pilot is proven, then document how other engines should be onboarded.

---

## Phase XII — Formalized CLI/API/MCP Interface Surfaces

---

## [x] Track 81: Interface Surface Contract and Capability Registry (archived)
*Link: [./conductor/tracks/archive/track81_interface_surface_contract_20260706/](./conductor/tracks/archive/track81_interface_surface_contract_20260706/)*
- **Dependencies**: Tracks 7, 46, 48, 49, 51, 52, 80
- **Parallelization Node**: Interface Contract Foundation
- **Why**: Define a canonical capability registry and interface contract so CLI, HTTP API, SDK, and MCP surfaces expose the same core behavior without drifting apart.

## [x] Track 82: CLI Contract Hardening and Stable Command Reference (archived)
*Link: [./conductor/tracks/archive/track82_cli_contract_hardening_20260706/](./conductor/tracks/archive/track82_cli_contract_hardening_20260706/)*
- **Dependencies**: Tracks 48, 49, 81
- **Parallelization Node**: CLI Product Surface
- **Why**: Formalize the existing `nlp-policy-nz` CLI as a stable user-facing interface with contract tests, structured output, exit code policy, and generated reference docs.

## [x] Track 83: Public API Contract Formalization (archived)
*Link: [./conductor/tracks/archive/track83_public_api_contract_formalization_20260706/](./conductor/tracks/archive/track83_public_api_contract_formalization_20260706/)*
- **Dependencies**: Tracks 46, 48, 51, 52, 81
- **Parallelization Node**: HTTP API Product Surface
- **Why**: Formalize the FastAPI and client SDK surface with versioned OpenAPI artifacts, request/response contracts, auth scopes, and compatibility tests.

## [x] Track 84: MCP Server Surface for Agentic Consumption (archived)
*Link: [./conductor/tracks/archive/track84_mcp_server_surface_20260706/](./conductor/tracks/archive/track84_mcp_server_surface_20260706/)*
- **Dependencies**: Tracks 43, 46, 48, 49, 51, 52, 81
- **Parallelization Node**: MCP Agent Surface
- **Why**: Expose a safe MCP server adapter over selected `nlp-policy-nz` capabilities, starting with read-only search, provenance, quality, ontology, and rules-as-code inspection tools.

## [x] Track 85: Cross-Surface Contract Governance and Release Automation (archived)
*Link: [./conductor/tracks/archive/track85_cross_surface_contract_governance_20260706/](./conductor/tracks/archive/track85_cross_surface_contract_governance_20260706/)*
- **Dependencies**: Tracks 39, 45, 49, 81, 82, 83, 84
- **Parallelization Node**: Interface Governance and CI
- **Why**: Add cross-surface conformance tests, docs generation, and release governance so CLI, HTTP API, SDK, and MCP contracts remain aligned over time.

---

## Phase XIII — HathiTrust-NZ Structured Archive Extraction

---

## [x] Track 93: FOI-O Empirical Promotion Evidence (archived; external gates remain)
*Link: [./archive/track93_foio_empirical_promotion_20260715/](./archive/track93_foio_empirical_promotion_20260715/)*
- **Issue**: #129
- **Why**: Replace placeholder evidence with real jurisdiction-isolated promotion evidence.

## [x] Track 94: HathiTrust-NZ Rights and Surface Assurance (archived; external gates remain)
*Link: [./archive/track94_hathi_rights_surface_assurance_20260715/](./archive/track94_hathi_rights_surface_assurance_20260715/)*
- **Issue**: #130
- **Why**: Add authoritative territorial rights provenance and verify advertised interfaces.

## [x] Track 95: Historical NZ OCR Engine Benchmark (archived; external gates remain)
*Link: [./archive/track95_historical_ocr_engine_benchmark_20260715/](./archive/track95_historical_ocr_engine_benchmark_20260715/)*
- **Issue**: #131
- **Why**: Empirically benchmark the four pinned OCR candidates using no-cost compute.

## [x] Track 96: Historical Parliament Held-Out Evaluation (archived; external gates remain)
*Link: [./archive/track96_parliament_heldout_evaluation_20260715/](./archive/track96_parliament_heldout_evaluation_20260715/)*
- **Issue**: #132
- **Why**: Produce rights-safe, adjudicated, volume-isolated empirical evaluation evidence.

## [x] Track 97: Archive Rights and Assurance Closeout (archived; external gates remain)
*Link: [./archive/track97_archive_rights_assurance_20260715/](./archive/track97_archive_rights_assurance_20260715/)*
- **Issue**: #133
- **Why**: Prove transitive effective access and complete mutation, compatibility and serializer assurance.

## [ ] Track 98: Global FOI Jurisdiction Extraction
*Link: [./tracks/track98_global_foi_jurisdiction_extraction_20260721/](./tracks/track98_global_foi_jurisdiction_extraction_20260721/)*
- **Issue**: [#144](https://github.com/edithatogo/nlp-policy-nz/issues/144); programme parent [foi-o #81](https://github.com/edithatogo/foi-o/issues/81)
- **Why**: Incrementally extract provenance-bearing candidate rules from legislation, Gazette/equivalent and FOI cases for every roadmap target.

---

## Phase XIV — Optional Governance Orchestration (Haystack)

---

## [x] Track 99: Haystack Optional Governance Orchestration Layer (archived)
*Link: [./archive/track99_haystack_governance_orchestration_20260728/](./archive/track99_haystack_governance_orchestration_20260728/)*
- **Issue**: [#189](https://github.com/edithatogo/nlp-policy-nz/issues/189)
- **Subissues**: [#190](https://github.com/edithatogo/nlp-policy-nz/issues/190), [#191](https://github.com/edithatogo/nlp-policy-nz/issues/191), [#192](https://github.com/edithatogo/nlp-policy-nz/issues/192), [#193](https://github.com/edithatogo/nlp-policy-nz/issues/193), [#194](https://github.com/edithatogo/nlp-policy-nz/issues/194)
- **Dependencies**: Tracks 15, 58, 60; optional extra only (`rag` / `orchestration`)
- **Parallelization Node**: Governance Orchestration Prototype
- **Why**: Prototype Haystack as a typed, deterministic, pipeline-first audit shell (spaCy adapters, legal indexing DAG, extractive span QA, local SAS/ExactMatch eval, onshore/air-gap deploy) without making it a required runtime or generative cloud default.

---

## Phase XV — Adoption Robustness, Jurisdiction Profiles & Bleeding-Edge

Programme parent: [#196](https://github.com/edithatogo/nlp-policy-nz/issues/196)

---

## [x] Track 100: Adopter DX, Slim Install and Honest Quickstart (implemented; external reconciliation complete)
*Link: [./tracks/track100_adopter_dx_slim_install_20260728/](./tracks/track100_adopter_dx_slim_install_20260728/)*
- **Issue**: [#197](https://github.com/edithatogo/nlp-policy-nz/issues/197)
- **Subissues**: [#204](https://github.com/edithatogo/nlp-policy-nz/issues/204), [#205](https://github.com/edithatogo/nlp-policy-nz/issues/205), [#206](https://github.com/edithatogo/nlp-policy-nz/issues/206)
- **Dependencies**: Tracks 38, 48
- **Parallelization Node**: Adopter Experience
- **Why**: One fixture-first path; slim default install; honest Compose/QUICKSTART alignment.

## [x] Track 101: Core Framework Coverage and Auth/Env Honesty (implemented; external reconciliation complete)
*Link: [./tracks/track101_core_coverage_auth_honesty_20260728/](./tracks/track101_core_coverage_auth_honesty_20260728/)*
- **Issue**: [#198](https://github.com/edithatogo/nlp-policy-nz/issues/198)
- **Subissues**: [#207](https://github.com/edithatogo/nlp-policy-nz/issues/207), [#208](https://github.com/edithatogo/nlp-policy-nz/issues/208), [#209](https://github.com/edithatogo/nlp-policy-nz/issues/209)
- **Dependencies**: Tracks 23, 46, 51
- **Parallelization Node**: Quality & Security Honesty
- **Why**: Coverage gate includes core framework; Compose/prod auth defaults match ops docs; env profiles ignored.

## [x] Track 102: NZ Evidence Adoption Gate (implemented; external reconciliation complete)
*Link: [./tracks/track102_nz_evidence_adoption_gate_20260728/](./tracks/track102_nz_evidence_adoption_gate_20260728/)*
- **Issue**: [#199](https://github.com/edithatogo/nlp-policy-nz/issues/199)
- **Subissues**: [#210](https://github.com/edithatogo/nlp-policy-nz/issues/210), [#211](https://github.com/edithatogo/nlp-policy-nz/issues/211)
- **Coordinates**: [#132](https://github.com/edithatogo/nlp-policy-nz/issues/132), [#133](https://github.com/edithatogo/nlp-policy-nz/issues/133), [#144](https://github.com/edithatogo/nlp-policy-nz/issues/144), [#129](https://github.com/edithatogo/nlp-policy-nz/issues/129)
- **Dependencies**: Tracks 93–98 (coordination; does not replace evidence producers)
- **Parallelization Node**: Adoption Evidence Gate
- **Why**: Machine-checkable readiness manifest so NZ quality claims stay evidence-gated.

## [x] Track 103: Config-Driven Jurisdiction Profiles (implemented; external reconciliation complete)
*Link: [./tracks/track103_jurisdiction_profiles_20260728/](./tracks/track103_jurisdiction_profiles_20260728/)*
- **Issue**: [#200](https://github.com/edithatogo/nlp-policy-nz/issues/200)
- **Subissues**: [#212](https://github.com/edithatogo/nlp-policy-nz/issues/212), [#213](https://github.com/edithatogo/nlp-policy-nz/issues/213), [#214](https://github.com/edithatogo/nlp-policy-nz/issues/214), [#215](https://github.com/edithatogo/nlp-policy-nz/issues/215)
- **Extends**: [#144](https://github.com/edithatogo/nlp-policy-nz/issues/144), [#143](https://github.com/edithatogo/nlp-policy-nz/issues/143)
- **Dependencies**: Track 98
- **Parallelization Node**: Multi-Jurisdiction Packaging
- **Why**: YAML/JSON profiles + parameterized schemas so AU/other countries are not permanent NZ forks.

## [x] Track 104: CI Tiering and Publish-Gate Honesty (implemented; external reconciliation complete)
*Link: [./tracks/track104_ci_tiering_publish_honesty_20260728/](./tracks/track104_ci_tiering_publish_honesty_20260728/)*
- **Issue**: [#201](https://github.com/edithatogo/nlp-policy-nz/issues/201)
- **Subissues**: [#216](https://github.com/edithatogo/nlp-policy-nz/issues/216), [#217](https://github.com/edithatogo/nlp-policy-nz/issues/217), [#218](https://github.com/edithatogo/nlp-policy-nz/issues/218)
- **Dependencies**: Tracks 45, 92
- **Parallelization Node**: CI/CD Efficiency
- **Why**: Fast PR lane vs nightly full matrix; sandbox vs production publish honesty; self-heal policy.

## [ ] Track 105: Bleeding-Edge SOTA Spike (Optional Extras)
*Link: [./tracks/track105_bleeding_edge_sota_spike_20260728/](./tracks/track105_bleeding_edge_sota_spike_20260728/)*
- **Issue**: [#202](https://github.com/edithatogo/nlp-policy-nz/issues/202)
- **Subissues**: [#219](https://github.com/edithatogo/nlp-policy-nz/issues/219), [#220](https://github.com/edithatogo/nlp-policy-nz/issues/220), [#221](https://github.com/edithatogo/nlp-policy-nz/issues/221), [#222](https://github.com/edithatogo/nlp-policy-nz/issues/222)
- **Dependencies**: Tracks 58, 60, 99; MCP interface lineage; optional extras only
- **Parallelization Node**: Bleeding-Edge Evaluation
- **Why**: Constrained decoding, hybrid GraphRAG, MCP polish, and local eval harness behind extras — never required, never promotion oracles.

---

## [ ] Track: Cognitive-autopsy source fidelity and neutral export

Track ID: `cognitive_autopsy_source_fidelity_20261108`

[Specification, plan and evidence](./tracks/cognitive_autopsy_source_fidelity_20261108/index.md)

- **Lineage**: existing HDC design profile and closed [#313](https://github.com/edithatogo/nlp-policy-nz/issues/313); this track records new implementation work rather than reopening or reclassifying that issue.
- **Coordination**: [rcagent #117](https://github.com/edithatogo/rcagent/pull/117), [learningfromharm #8](https://github.com/edithatogo/learningfromharm/pull/8), [corpus-cases-medilegal-nz #30](https://github.com/edithatogo/corpus-cases-medilegal-nz/pull/30).
- **Dependencies**: existing source-trace, temporal, profile, Polars and provenance interfaces; compatibility must be demonstrated before reuse. Optional clinical packages are not prerequisites for raw-text fidelity.
- **Ownership**: neutral extraction and reusable export only; capture stays with `archive-govt-nz`, research labels with `learningfromharm`, and decision-time interpretation/qualification with `rcagent`.
- **Status**: planned; no model run, source admission, runtime change or data publication from registration.
