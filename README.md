# MLSecOps Reference Model & Practical Guide

> **Languages:** **English (Default)** · [فارسی (Persian)](README.fa.md) · [中文 (简体)](README.zh.md)

> **Open-source MLSecOps reference model and practical guide for AI security, LLM/RAG, agentic AI, and secure MLOps.**

[![Status](https://img.shields.io/badge/status-stable-blue)](CHANGELOG.md)
[![Version](https://img.shields.io/badge/version-v2.0.0-lightgrey)](CHANGELOG.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21206780.svg)](https://doi.org/10.5281/zenodo.21206780)
[![Documentation](https://img.shields.io/badge/docs-mhaghighian.github.io%2FMLSecOps-blue)](https://mhaghighian.github.io/MLSecOps/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-green.svg)](LICENSE)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668/badge)](https://www.bestpractices.dev/projects/15668)
[![OpenSSF Baseline](https://www.bestpractices.dev/projects/15668/baseline)](https://www.bestpractices.dev/projects/15668)

**MLSecOps Reference Model & Practical Guide** is an open-source reference model and engineering handbook for **AI security**, **machine learning security**, and **secure MLOps** across the full ML lifecycle — from data and training through deployment, runtime monitoring, SOC, and governance.

It defines an actionable **lifecycle control model (`CP 1–10`)**, machine-readable **Evidence Pack JSON Schema**, **OPA/Conftest Policy-as-Code** admission samples, and **Secure-by-Design** blueprints covering **LLM security**, **RAG security**, **agentic AI**, **MCP**, **AI supply chain security**, and **DevSecOps** patterns for production AI systems. Independent open-source reference model and guide — not a product manual or an official OWASP, NIST, or ISO standard.

**New here?** Start with [Getting started](GETTING-STARTED.md) (terms + role paths). Do not jump straight into the middle of Chapters 7 or 12.

| | |
|---|---|
| **Read online (recommended)** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **Source repository** | [github.com/MHaghighian/MLSecOps](https://github.com/MHaghighian/MLSecOps) |
| **Authors** | [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001) |
| **Maintainer site** | [mhsec.me](https://mhsec.me) |
| **Latest release** | [v2.0.0](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.0) |
| **Cite (DOI)** | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) |
| **OpenSSF** | [Best Practices Passing](https://www.bestpractices.dev/projects/15668) · [Baseline-2](https://www.bestpractices.dev/projects/15668) |

---

## Who is this for?

Security engineers, ML/MLOps teams, architects, and risk owners who need a **practical MLSecOps** reference aligned primarily with **ISO/IEC 27090:2026**, alongside MITRE ATLAS, NIST AI RMF / IR 8596, ISO/IEC 42001, OpenSSF Secure MLOps, CSA MAESTRO, and OWASP — with operational controls, evidence, and rollout guidance.

---

## What this guide adds

This project defines an independent **MLSecOps reference architecture and control model**, cross-mapped to **ISO/IEC 27090:2026**, ISO/IEC 42001, MITRE ATLAS, NIST AI RMF / IR 8596, OpenSSF Secure MLOps, CSA MAESTRO, and OWASP. Its core operational contributions are:

1. **Ten lifecycle control points (`CP 1–10`)** — one continuous control thread from change initiation through runtime and SOC  
2. **Blocking release decisions** at control points **4, 7, 8** (CP 7 blocking at Level 2+) — separately, a mandatory **integrity/provenance checkpoint at CP 9** bound to the CP 8 digest at admission to close the TOCTOU gap  
3. **Auditable `Evidence Pack`** per release — with a machine-readable JSON Schema ([`schemas/`](schemas/README.md)), OPA/Conftest admission & Kubernetes workload samples ([`policies/`](policies/README.md)), and companion static scanner/QA tooling ([`scripts/`](scripts/README.md) · `tests/`)  
4. **[Implementation Reference](chapters-en/17-appendix-e-implementation-reference.md)** — architecture cards, decision matrix, templates, playbooks, and end-to-end **Secure-by-Design** system blueprints (`E.7`)

Learn more: [Chapter 1 — What this guide adds](chapters-en/01-intro.md#what-this-guide-adds-beyond-isoiec-27090-owasp-openssf-and-nist). See also [Getting started](GETTING-STARTED.md).

---

## How MLSecOps v2.0.0 compares technically to ISO/IEC 27090:2026, OWASP (AISVS / MLSVS / LLMSVS), OpenSSF, CSA, MITRE ATLAS, NIST, and Google SAIF

This repository is **not** meant to replace international standards or vendor security tools. Wherever AI cybersecurity threats and mitigations overlap, this guide aligns primarily to **`ISO/IEC 27090:2026`** and cross-maps community specifications as companions. Below is a strictly **technical comparison** showing side-by-side which engineering controls **MLSecOps v2.0.0** implements vs. what external standards provide.

### Technical capability matrix (MLSecOps Reference Model & Practical Guide v2.0.0 vs. external frameworks)

![MLSecOps Reference Model & Practical Guide v2.0.0 — Technical Comparison](assets/diagrams/standards-comparison-en.png)

| Technical capability | **MLSecOps Reference Model & Practical Guide v2.0.0** | `ISO/IEC 27090` | `OWASP AISVS` | `OWASP MLSVS / LLMSVS` | `OWASP Top 10 / AI Exch.` | `OpenSSF MLOps` | `CSA MAESTRO / AARM` | `Google SAIF` | `MITRE ATLAS` | `NIST AI RMF / ISO 42001` |
|---|---|---|---|---|---|---|---|---|---|---|
| **Core AI threat taxonomy** (`poisoning`, `evasion`, `MIA`, `inversion`, `extraction`) | **Covered** (`Ch. 3–5, 12` → `CP 4, 7`) | **Normative** (`Cl. 6.2–6.11`, `Cl. 7` tradeoffs) | Checklist (`C1, C2, C11`) | `MLSVS`: incubator charter; `LLMSVS`: `V2, V3` | **Encyclopedia** + `LLM01–10` | 9-stage threat matrix | Layer 1–2 threats | High-level pillars | **Canonical TTP DB** (`AML.T*`) | Risk categories |
| **Executable CI/CD conformance schema** (`Evidence Pack` JSON + `CP 8 ↔ CP 9` digest bind) | **Executable** (Draft 2020-12 Schema + Rego) | Prose only (`No schema`) | Checklist IDs only (`No schema`) | Checklist / charter (`No schema`) | Prose only | Conceptual stages (`No schema`) | Abstract `R1–R9` (`No JSON/Rego`) | Prose only | None | Clauses only (`No CI schema`) |
| **Supply-chain provenance** (`in-toto` v1, DSSE, Witness, Archivista, CycloneDX AI-BOM) | **Executable** (Schemas + `--emit-*` + Witness Rego) | Prose (`Cl. 6.11.4`, `Annex B`) | Checklist (`C6`) | `LLMSVS V2, V7` (`MLSVS`: charter) | Concept (`LLM03`) | **`SLSA` / `Sigstore` toolchain integration** | L1/L6 prose | Concept | Attack TTPs (`AML.T0010/18`) | Policy clauses |
| **Built-in static binary & header scanner** (`Pickle VM`, `ZIP` LFH/CRC, `GGUF` KV, `ONNX`, `ST`, `NumPy object`) | **Built-in** (`ai_security_scan.py`, `1.44 ms` median, 0-dep) | None | None | None | None | None | None | None | None | None |
| **MCP & coding-agent checks** (`MCP09` pin, shadow `npx`, Unicode Tags, remote `$ref`, depth DoS, elicitation) | **Executable** (`Rego` + `MCP-*` scanner + `App. C`) | General tool injection (`Cl. 6.9–6.10`) | **Granular** `C10` + `App. C` (`Checklist`) | `LLMSVS V6` (`MLSVS`: None) | `MCP01–10` / `ASI` taxonomy | Not MCP-specific | L7 threats + `AARM` | High-level only | `AML.T0053`, `T0110` | Not MCP-specific |
| **Agentic runtime policy** (`Intent Gate`, fail-closed PDP `C9.5.8`, pinned skills, mTLS/DPoP, `<= 4` hops) | **Executable** (`runtimeAgentConfig` + `Rego`) | Least privilege (`Cl. 6.11.4`) | `C9` / `C10.3.5` checklist | `LLMSVS V6` checklist | `ASI02/03/06–08` prose | Not agentic-focused | **Dedicated `R1–R9` runtime spec** | High-level only | Agent attack paths | Oversight themes |
| **RAG backup purge, immutable ACLs & multi-tenant `KV Cache` isolation** | **Executable** (`backupRevocationVerified`, `metadataTagsImmutable`, `tenantKvPartitioned` Rego) | Data/RAG prose (`Cl. 6.2–6.6`) | `C7`, `C8` checklist | `LLMSVS V4, V5` checklist | `LLM08` prose | Vector store notes | L2 Data prose | High-level data pillar | `AML.T0070` | `Annex B.7` data management |
| **Distributed pretraining (`E.1.8` `DDP/FSDP/RLHF/DPO`, `NCCL` isolation, reward hacking) & Federated ML** | **Executable** (`trainingClusterConfig` + `Rego` + `Ch. 5` FedML) | **Federated prose** (`Annex C`) | `C3.5.2`, `C11` checklist | `MLSVS` charter (`LLMSVS`: None) | Minimal | Training threats (`No DDP Rego`) | L4 Infra prose | Infra pillar | Poisoning TTPs | Lifecycle governance |
| **Kubernetes inference (`vLLM`) & Local Runner (`E.1.7`) admission hardening** | **Executable** (`policies/k8s/` Rego + `localRunnerConfig`) | Infra prose (`Annex A`) | `C4` checklist | `LLMSVS V1` checklist | Concept (`LLM04/10`) | Deploy prose (`No K8s Rego`) | L4 Infra prose | Cloud patterns | `AML.T0040` | Operational governance |
| **Privacy-safe SOC telemetry (`rawPromptLoggingDisabled`) & deterministic benchmark** | **Executable** (`Rego` + `Ch. 10/E.5` + `18`-case suite) | Runtime prose (`Annex A`) | `C12` checklist | `LLMSVS V3, V8` checklist | Monitoring guidance | Monitoring stage | L5 + `R9` telemetry | Monitoring pillar | Detection TTPs | `IR 8596` Detect/Respond |

### Framework-by-framework technical delta (engineering capabilities only)

| Framework / Standard | Technical engineering added by **MLSecOps v2.0.0** (absent in external framework) | Specific technical depth where external framework complements **MLSecOps v2.0.0** |
|---|---|---|
| **MLSecOps Reference Model & Practical Guide v2.0.0** *(This Project)* | Unifies `CP 1–10` lifecycle gates, Draft 2020-12 JSON Schemas (`Evidence Pack`, `MLS-*` L1–L3), `OPA/Conftest` Rego admission (`CP 4/7/8 ↔ CP 9` + K8s `vLLM`), `in-toto` v1 / `DSSE` / `Witness` / private `Archivista` provenance, `E.1.8` distributed pretraining (`DDP`/`FSDP`/`RLHF`/`DPO`), `KV Cache` isolation, Vector DB backup purge, `E.1.7` local runner isolation, and `scripts/ai_security_scan.py` (`18` fixtures: `12/12` recall, `0/6` FPR, `1.438 ms` median latency, `7/7` policy accuracy) | Serves as an executable integration layer complementing upstream normative ISO/IEC clauses, exhaustive manual checklist catalogs (`OWASP AISVS`), adversary TTP databases (`MITRE ATLAS`), and live transparency tooling (`OpenSSF Sigstore/SLSA`) |
| **ISO/IEC 27090:2026** *(Primary baseline)* | Adds machine-verifiable JSON Schemas (`Evidence Pack`, `MLS-*`), fail-closed `OPA/Conftest` admission gates (`CP 4/7/8 ↔ CP 9`), `Managed-API` snapshot hashes, `Pretraining-Distributed` (`E.1.8`) `NCCL`/DPO rules, `KV Cache` isolation rules, and `ai_security_scan.py` binary/MCP checks (`ISO/IEC 27090` is prose guidance only) | Formal classification of adversarial compromises (`Clauses 6.2–6.11`), mitigation tradeoffs (`Clause 7`: robustness vs. accuracy vs. privacy), and federated ML threat analysis (`Annex C`) |
| **OWASP AISVS (`v1.01` & `1.02-dev`)** | Converts requirements into executable JSON Schema fields (`C3.2.2`, `C3.5.2`, `C8.1.2`, `C8.2.2`, `C9.3.10–14`, `C9.5.8`, `C10.4.13–22`), fail-closed Rego admission checks, and automated MCP schema AST scanners (`MCP-REF-01`, `MCP-SCHEMADEPTH-01`, `MCP-ELICIT-01`) verified by deterministic benchmarks ([Standards Alignment](references/STANDARDS-ALIGNMENT.md)) | Broad manual verification catalog spanning 280+ granular L1–L3 application & coding-agent test items across `C1–C12` + `Appendix C` |
| **OWASP MLSVS & LLMSVS** *(Incubator projects)* | Delivers active, maintained, executable controls across classical ML, LLM, Agentic, MCP, and Pretraining (`MLS-*` schemas, `OPA/Conftest` policies, `in-toto` v1 / DSSE, `ai_security_scan.py`); **`MLSVS` (`2023`) currently contains only a project charter without published controls, schemas, or policies** | `LLMSVS` (`V1–V8`) contributes dedicated ASVS-style LLM checklist items, including continuous/online weight-learning considerations (`V3`) |
| **OWASP AI Exchange & LLM / Agentic / MCP Top 10** | Turns threat lists into hard CI/CD release gates (`CP 4/7/8 ↔ CP 9`), `Evidence Pack` JSON contracts, K8s `vLLM` Rego rules, and `MCP09`/binary serialization static checks | Deep open community encyclopedia (`OWASP AI Exchange`) and granular domain threat catalogs (`LLM01–10`, `MCP01–10`, `ASI`) |
| **OpenSSF *Visualizing Secure MLOps* (2025)** | Separates blocking release decisions (`CP 4/7/8`) from digest-bound `CP 9` admission; adds `Evidence Pack` Draft 2020-12 schemas, `in-toto` v1 / DSSE wrapping, `Witness` Rego policies & private `Archivista` patterns, `Managed-API`, `KV Cache`, `MCP09`, `E.1.8` training cluster policies, and a binary model scanner | Deep integration architecture around `SLSA`, `Sigstore`/`Cosign`/`Rekor` transparency tooling, and multi-stage OSS build signing pipelines |
| **CSA MAESTRO & AARM** | Embeds `MAESTRO L1–L7` and `AARM R1–R9` ([AARM](references/AARM-ALIGNMENT.md)) into an executable data-to-SOC lifecycle (`CP 1–10`) backed by JSON Schemas, Rego gates, K8s serving rules, and MCP static scanning | Fine-grained 7-layer multi-agent threat modeling (`MAESTRO`) and runtime action-authorization architecture (`AARM R1–R9`) with formal runtime receipt semantics |
| **Google SAIF** | Provides concrete pipeline gates (`CP 1–10`), `policies/k8s/` inference workload Rego policies, `E.5` SOC playbooks, binary/MCP scanning, and `Evidence Pack` schemas rather than high-level principles | Hyperscale cloud-platform threat-defense design patterns for enterprise ML platform operators |
| **MITRE ATLAS** | Maps TTPs directly to enforceable CI admission thresholds (`agentMisalignmentScore`, `redTeamPhasesCompleted`), static scanner detections (`MODEL-*`, `MCP-*`), and privacy-safe SIEM detections | Canonical adversary technique/sub-technique catalog (`AML.T*`), kill-chain tactics, and curated real-world AI incident case studies |
| **NIST AI RMF / IR 8596 & ISO/IEC 42001 / 23894** | Operationalizes abstract risk functions (`Govern`/`Map`/`Measure`/`Manage`) into executable `CP 1–10` gates, K8s policies, `Evidence Pack` cryptographic receipts (`in-toto` v1 / DSSE), and `E.5` SOC IR playbooks | Structured risk-assessment methodologies, `NIST IR 8596` CSF 2.0 Detect/Respond/Recover profiles, and non-security AI dimensions (fairness, explainability, societal risk) |

### Honest strengths & current limitations

**Where this reference model is strongest:**
- **Actionable gate mechanics (`CP 4 / 7 / 8 ↔ CP 9`):** treats security validation and digest-bound deployment admission as enforceable CI/CD contracts rather than prose checklists.
- **Executable companion artifacts & conformance:** ships working Draft 2020-12 [`schemas/`](schemas/README.md) with canonical `https://in-toto.io/Statement/v1` + **DSSE** wrapping (`--emit-intoto` / `--emit-dsse`), **Witness** (`in-toto/witness`) & **Archivista** provenance graph patterns ([in-toto / Witness / Archivista Guide](references/INTOTO-WITNESS-ARCHIVISTA.md) · [`policies/witness/`](policies/witness/README.md)), formal `MLS-*` Conformance Profile (`Levels 1–3`), tested OPA/Conftest [`policies/`](policies/README.md) (Evidence Pack + Kubernetes inference workloads), and a zero-dependency header/MCP sample scanner ([`scripts/ai_security_scan.py`](scripts/README.md)) verified by a controlled benchmark ([`references/EVALUATION-BENCHMARK.md`](references/EVALUATION-BENCHMARK.md)).
- **Modern full-lifecycle breadth:** covers `Managed-API`, `Pretraining-Distributed` (`DDP`/`FSDP`/`RLHF`/`DPO` clusters in `E.1.8`), self-hosted models, `KV Cache` isolation (`PromptPeek`/`KV-Cloak`/`VReparo`), Vector DB backup revocation, Docker Model Runner (`E.1.7`), and `MCP09` rug-pull pinning alongside classic ML.

**Known limitations & gaps (transparent by design):**
1. **Single-maintainer open-source project:** independent community work, not backed by standards-body consensus or usable as a formal ISO/OWASP certification claim.
2. **Controlled benchmark vs. longitudinal field telemetry:** [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) and unit/negative checks (`scripts/verify_repo.py`) verify scanner recall, zero false positives on included edge cases, and policy accuracy deterministically on constructed CVE-class fixtures (`12/12` recall, `0/6` FPR, `7/7` policy fixtures), **not** multi-organization longitudinal production incident-reduction telemetry. Built-in sample checks complement — never replace — dedicated production tools (`ModelScan`, `Garak`, `Promptfoo`, `Kyverno`, `Gitleaks`).
3. **Copyrighted standard text & conceptual-only edge mappings:** [Standards Alignment](references/STANDARDS-ALIGNMENT.md) and [Chapter 15](chapters-en/15-conclusion-appendix.md#appendix-isoiec-270902026-clause-cross-reference) cross-map **ISO/IEC 27090:2026**, **ISO/IEC 42001**, **OWASP AISVS (`C1–C12`)**, **CSA MAESTRO (`L1–L7`)**, **NIST IR 8596**, and **MITRE ATLAS** by clause topic and requirement; verbatim ISO/IEC clause text is never reproduced due to copyright, and Google SAIF / NIST AI 600-1 remain high-level thematic bridges.
4. **Hyperscaler hardware silicon manufacturing out of scope:** while `E.1.8` covers self-managed multi-node GPU cluster security (`NCCL`/RoCE isolation, worker attestation, checkpoint signing, SFT-to-DPO validation gates), underlying custom-silicon hardware-fabric manufacturing remains the cloud provider's shared-responsibility boundary.

---

## Topics covered

| Area | Chapters / focus |
|------|------------------|
| **MLSecOps & threat modeling** | Scope, risk, autonomous AI threats |
| **Data security & privacy** | Training data, PII, augmentation confidentiality |
| **AI / ML supply chain** | Model artifacts, provenance, signing |
| **Secure ML lifecycle** | Ten control points, release decisions you may implement in CI/CD, Evidence Pack |
| **LLM security & RAG** | Gateway, guardrails, prompt injection, retrieval ACL |
| **Agentic AI & MCP** | Tool policy, Intent Gate, scoped execution |
| **Runtime & SOC** | Monitoring, detection, incident response |
| **Governance & compliance** | Evidence, maturity roadmap, Kubernetes patterns |

---

## Why MLSecOps?

Traditional DevSecOps does not fully address model artifacts, training data, LLMs, RAG, agents, or runtime AI risks.

**MLSecOps** extends existing security practices with lifecycle-specific controls, evidence generation, and AI-focused governance — without replacing your CI/CD or MLOps platform.

---

## Key features

- Ten-point **lifecycle control model** and release decision points (CP 8 bound to CP 9 at admission)  
- **`Evidence Pack`** methodology per release — plus machine-readable [`schemas/`](schemas/) and OPA samples in [`policies/`](policies/)  
- **[Implementation Reference](chapters-en/17-appendix-e-implementation-reference.md)** — architecture cards, templates, playbooks  
- **Threat / control / tool mapping** ([Ch.12](chapters-en/12-threat-control-tools-map.md))  
- **LLM, RAG, Agent, and MCP** security ([Ch.7](chapters-en/07-llm-rag-security.md) · [Ch.8](chapters-en/08-agentic-ai-security.md))  
- **AI supply chain** and model artifact security ([Ch.5](chapters-en/05-model-artifact-supply-chain.md))  
- **Kubernetes** reference patterns ([Ch.16](chapters-en/16-kubernetes-deployment-reference.md))  
- SOC integration, governance, case studies, and maturity roadmap  

---

## Quick start

| | |
|---|---|
| **Read online** | [Documentation site](https://mhaghighian.github.io/MLSecOps/) — full guide, search, TOC |
| **Markdown** | [Table of Contents](chapters-en/TABLE-OF-CONTENTS.md) · [Chapter 1](chapters-en/01-intro.md) |
| **Role-based paths** | [GETTING-STARTED.md](GETTING-STARTED.md) |
| **Contribute** | [CONTRIBUTING.md](CONTRIBUTING.md) · [Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) |

| Role | Start here |
|------|------------|
| Executive / risk | [Ch.1](chapters-en/01-intro.md) → [Ch.2](chapters-en/02-scope-risk-threat-model.md) → [Ch.14](chapters-en/14-maturity-roadmap.md) |
| Security engineer | [Ch.2](chapters-en/02-scope-risk-threat-model.md) → [Ch.6](chapters-en/06-pipeline.md) → [Ch.12](chapters-en/12-threat-control-tools-map.md) |
| ML / MLOps | [Ch.6](chapters-en/06-pipeline.md) → [Ch.5](chapters-en/05-model-artifact-supply-chain.md) |
| LLM / RAG / Agent | [Ch.7](chapters-en/07-llm-rag-security.md) → [Ch.8](chapters-en/08-agentic-ai-security.md) |
| Production rollout | [Appendix E](chapters-en/17-appendix-e-implementation-reference.md) → [Ch.6](chapters-en/06-pipeline.md) |

Project status, roadmap, and governance: [GOVERNANCE.md](GOVERNANCE.md) · [DESIGN.md](DESIGN.md) · [CHANGELOG.md](CHANGELOG.md) · [DCO.md](DCO.md).

---

## Architecture

Executive lifecycle (detail in [Chapter 6](chapters-en/06-pipeline.md)):

![MLSecOps lifecycle control model — ten control points from change initiation through monitoring and release decisions](assets/diagrams/01-intro_02.png)

**Coverage:** classic ML · LLM · RAG · managed AI APIs · agents · MCP · Shadow AI · supply chain · runtime · SOC · governance · Kubernetes patterns.

---

## Downloads

**Latest release:** **v2.0.0** · [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780)

| Format | Link |
|--------|------|
| **Documentation site** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) |
| **Markdown** | `chapters-en/` in this repository |
| **Source (ZIP)** | [v2.0.0 archive](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.0.zip) |

All releases: [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases). Pre-built **DOCX** (and **PDF** when conversion succeeds) plus `HANDBOOK-SHA256SUMS.txt` are attached automatically on new `v*.*.*` release tags via [`.github/workflows/handbook-artifacts.yml`](.github/workflows/handbook-artifacts.yml); for historical releases (`v1.1.1`–`v1.3.0`) or custom builds, generate Word locally (below).

### Build DOCX yourself

Generate the printable Word edition from the markdown sources:

```bash
pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py --render-mermaid
```

**Output:** `dist/MLSecOps-Reference-Model-v{version}.docx` (version read from [CITATION.cff](CITATION.cff)). Export PDF from Word (or Pandoc) if needed.

| Option | Purpose |
|--------|---------|
| `--render-mermaid` | Render missing diagram PNGs from `assets/diagrams/source/*.mmd` (uses system Chrome or Edge) |
| `--reference path/to/file.docx` | Override the Word style template |
| `--output path/to/file.docx` | Custom output path |
| `--skip-validate` | Skip post-build content checks |

The build uses **Pandoc** with the project Word template (`scripts/templates/reference.docx`, or auto-download from the [v1.0.0 Release DOCX](https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/MLSecOps-Practical-Reference-Guide-v1.0.0.docx) on first run). Template details: [scripts/templates/README.md](scripts/templates/README.md). Maintainer checklist: [RELEASING.md](RELEASING.md).

### Verify schemas, policies, and static checks locally

```bash
python -m pip install -r requirements-pages.txt jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/models/
```

See [scripts/README.md](scripts/README.md) for rule IDs (`MCP-*` / `MODEL-*`) and [policies/README.md](policies/README.md) for admission policy usage.

---

## Frequently asked questions

| Question | Answer |
|----------|--------|
| **What is MLSecOps?** | Security practices for the ML/AI lifecycle — extending DevSecOps with model, data, LLM, RAG, agent, and runtime controls. |
| **Is this an official OWASP or NIST document?** | No. It references those frameworks but is an independent open-source guide (CC BY-SA 4.0). |
| **Where should I start reading?** | [Documentation site](https://mhaghighian.github.io/MLSecOps/) or [Chapter 1](chapters-en/01-intro.md). |
| **How do I cite this work?** | Use the [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) or [CITATION.cff](CITATION.cff). |

---

## Repository structure

```text
MLSecOps/
├── chapters-en/          # Guide chapters (English, Ch. 1–16 + Appendix E + TOC)
├── assets/diagrams/      # Diagram PNGs and Mermaid source (.mmd / .svg)
├── policies/             # OPA / Conftest Policy-as-Code (Evidence Pack + k8s/)
├── schemas/              # Machine-readable Evidence Pack JSON Schema + examples
├── references/           # Complementary alignment docs (e.g. AARM)
├── releases/             # Release notes bodies & historical release index
├── scripts/              # Build, verification & zero-dep AI security scan tooling
├── tests/                # Targeted unit tests for scanner & verification checks
├── dist/                 # Local DOCX/PDF output (gitignored)
├── GETTING-STARTED.md    # Role-based reading paths
├── CITATION.cff          # Citation metadata (DOI)
├── CHANGELOG.md
└── .github/workflows/    # Pages deploy, docs CI, DCO, pip-audit, releases, artifacts
```

---

## Community feedback

We welcome review from practitioners.

- **Bug or typo:** [Open an issue](https://github.com/MHaghighian/MLSecOps/issues)  
- **Suggestion / discussion:** [GitHub Discussions](https://github.com/MHaghighian/MLSecOps/discussions)  
- **Pull request:** see [CONTRIBUTING.md](CONTRIBUTING.md)  

If you review the guide and agree to be listed, we can add your name under **Community reviewers** (with your permission only).

**Share this project:** linking from LinkedIn, blog posts, OWASP community threads, Dev.to, or internal security wikis helps others discover the project and improves search visibility for `MLSecOps`, `MLSecOps Reference Model`, and `MLSecOps Practical Reference Guide`.

---

## Cite this work

See [CITATION.cff](CITATION.cff) for machine-readable metadata.

**Authors:** [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001)

```text
Haghighian, M., & Gharedaghi, A. (2026). MLSecOps Reference Model & Practical Guide (v2.0.0).
Zenodo. https://doi.org/10.5281/zenodo.21206780
```

---

## Frameworks referenced

- **ISO/IEC 27090:2026** (*Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems*, primary AI security standard)  
- ISO/IEC 42001 · ISO/IEC 23894 · ISO/IEC 27001 / 27002  
- MITRE ATLAS  
- NIST AI RMF · NIST Cyber AI Profile (IR 8596 iprd)  
- OpenSSF MLSecOps Whitepaper (2025)  
- CSA MAESTRO & CSA AARM — [AARM Alignment](references/AARM-ALIGNMENT.md) (agentic runtime; complementary mapping)  
- OWASP AI Exchange (https://owaspai.org/ — open community companion & contributor to ISO/IEC 27090) · OWASP LLM Top 10 (2025) · OWASP Agentic / MCP · OWASP ML Top 10 (draft)  
- EU AI Act

---

## Contributing · License

| | |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute |
| [LICENSE](LICENSE) | CC BY-SA 4.0 |
| [SECURITY.md](SECURITY.md) | Report issues in this repo |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Community standards |

Questions: [Issues](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions).
