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

## How MLSecOps Reference Model & Practical Guide v2.0.0 complements external standards

This repository builds **on top of** — and is never meant to replace — international standards, community catalogs, or security tools. Wherever threats and mitigations overlap, this guide aligns primarily to **`ISO/IEC 27090:2026`** and cross-maps `OWASP`, `MITRE ATLAS`, `CSA`, `OpenSSF`, `NIST`, and `Google SAIF` as authoritative foundations. Upstream standards intentionally stay **vendor- and tool-agnostic**; below is how responsibilities are shared and where each project adds depth.

### Complementary technical landscape (`MLSecOps Reference Model & Practical Guide v2.0.0` alongside external frameworks)

![MLSecOps Reference Model & Practical Guide v2.0.0 — Complementary Technical Landscape](assets/diagrams/standards-comparison-en.png)

| Technical layer / capability | **MLSecOps Reference Model & Practical Guide v2.0.0** | `ISO/IEC 27090` | `OWASP AISVS` | `OWASP MLSVS / LLMSVS` | `OWASP Top 10 / AI Exch.` | `OpenSSF MLOps` | `CSA MAESTRO / AARM` | `Google SAIF` | `MITRE ATLAS` | `NIST AI RMF / ISO 42001` |
|---|---|---|---|---|---|---|---|---|---|---|
| **Normative AI compromises & tradeoffs** (`poisoning`, `evasion`, `MIA`, `inversion`, `Cl. 7`) | **Aligned + Gated** (`Cl. 5–7 & Anx A–C` → `CP 4/7`) | **Leads (Normative)** (`Cl. 6–7`, `Annex C`) | Aligned (`C1, C2, C11`) | Partial (`MLSVS` charter; `LLMSVS V2`) | **Co-Author** (`AI Exch.` feeds `27090`) | Aligned (9-stage lifecycle) | Aligned (`L1–L2` layers) | Aligned (platform pillars) | Shared adversarial basis | Shared risk context |
| **Granular verification catalog breadth** (`L1–L3` testable requirements) | Core subset in schemas & Rego | High-level principles | **Leads (280+ items)** (`C1–C12` + `App. C`) | `LLMSVS V1–8` (`MLSVS`: `2023` charter) | Checklists (`LLM/MCP Top 10`) | Stage control map | Threat grid (`L1–L7`/`R1–R9`) | 6 core pillars | Tactic mitigations | **Governance** (`42001 Annexes`) |
| **Adversary TTPs & incident intelligence** (`AML.T*` & empirical case studies) | Mapped (`Ch. 3, 10, 13` & `E.5`) | Compromise types | Threat links | LLM focus | **Leads (Lists)** (`LLM/ASI/MCP Top 10`) | Pipeline threats | **Agentic `L1–L7`** multi-agent | Cloud threat model | **Leads (CTI)** (`AML.T*` + incidents) | `Map` risk scope |
| **Supply-chain tooling & signing infra** (`SLSA`, `Sigstore`, `in-toto` v1, `DSSE`) | **Schemas + Rego** (`in-toto` v1 / DSSE / Witness / AI-BOM) | Guidance (`Cl. 6.11.4`, `Anx B`) | `C6` checklist | `LLMSVS V2, V7` | `LLM03` risk item | **Leads (Tooling)** (`SLSA` / `Sigstore` / `Rekor`) | `L1 / L6` concepts | Enterprise controls | `AML.T0010/18` TTPs | `GV-SC` / `Cl. 8.4` |
| **Agentic threat modeling & runtime auth spec** (`Intent Gate`, PDP, `AARM`) | **Rego + Bridge** (`pdpTimeoutFailClosed`, `AARM` bridge) | Least privilege (`Cl. 6.11.4`) | **Leads (`C9`)** granular items | `LLMSVS V6` checklist | `ASI` / `MCP` initiatives | Scope: classic MLOps | **Leads (Spec)** (`MAESTRO` + `AARM R1–R9`) | HITL cloud patterns | `AML.T0053`, `T0110` | Oversight governance |
| **RAG, `KV Cache` isolation & Pretraining / FedML** (`E.1.8`, `Annex C`) | **Schemas + Rego** (`E.1.8`, `KV` reuse, backup purge, `Ch. 5` FedML) | **Leads (FedML prose)** (`Annex C`) | `C3.5.2`, `C7–C8` items | `LLMSVS V3–V5` (incl. `V3` online learning) | `LLM08` RAG & embeddings | General training stage | `L2 / L4` data & compute | Training infra | `AML.T0070` RAG poison | `Annex B.7` data lineage |
| **Executable CI/CD contracts** (`Draft 2020-12` schemas + fail-closed `Rego` + K8s `vLLM`) | **Executable Layer** (JSON Schemas + Rego + K8s `vLLM`) | Tool-agnostic standard | Tool-agnostic spec | Checklist / charter | Knowledge & rankings | Whitepaper / concepts | Architecture / spec | Executive / cloud guide | Adversary DB | Management / `CSF` |
| **Built-in static binary & MCP scanner** (`Pickle`, `GGUF`, `ONNX`, `MCP09`, `18`-case suite) | **Built-in Sample** (`ai_security_scan.py`: `12/12`, `0/6` FPR) | Defers to tools | Defers to tools | Lists external tools | Lists external tools | Points to `Sigstore` | Spec-only (no scanner) | Recommends scanners | Detection guidance | `IR 8596` `CSF` profiles |

### Shared ground vs. specialized depth by framework

| Framework / Standard | Shared technical ground | Where external framework leads technically | What **MLSecOps v2.0.0** contributes as an executable companion |
|---|---|---|---|
| **MLSecOps Reference Model & Practical Guide v2.0.0** *(This Project)* | Shared AI lifecycle controls across data, training, supply chain, RAG/LLM, agentic/MCP, K8s serving, and SOC | Relies on upstream normative standards (`ISO/IEC 27090`), exhaustive manual test catalogs (`OWASP AISVS`), CTI databases (`MITRE ATLAS`), and production security tools (`ModelScan`, `Garak`, `Kyverno`, `Sigstore`) | Connects them through runnable Draft 2020-12 JSON Schemas (`Evidence Pack`, `MLS-*` L1–L3), fail-closed `OPA/Conftest` admission gates (`CP 4/7/8 ↔ CP 9` + K8s `vLLM`), `in-toto` v1 / `DSSE` / `Witness` / private `Archivista` patterns, `E.1.8` distributed pretraining, and a deterministic `18`-case static sample scanner |
| **ISO/IEC 27090:2026** *(Primary baseline)* | Shared focus on poisoning, evasion, MIA, inversion, exfiltration, injection, supply-chain provenance, and federated ML (`Cl. 5–7`, `Anx A–C`) | Normative compromise definitions (`Cl. 6`), robustness–accuracy–privacy mitigation tradeoffs (`Cl. 7`), and federated threat taxonomy (`Annex C`) | Translates prose requirements into runnable `Evidence Pack` schemas, `CP 8 ↔ CP 9` digest binding, `Managed-API` hashes, `KV Cache` & `E.1.8` Rego gates, and static scanner checks |
| **OWASP AISVS (`v1.01` & `1.02-dev`)** | Shared verification goals across training integrity, RAG ACLs, agentic sandboxing, MCP transport/schema safety, and quantization re-checks | Breadth of **280+ granular L1–L3 requirements** across `C1–C12` + `Appendix C` (`AI for Code Generation`) for manual app/agent audits | Enforces priority requirements (`C3.2.2`, `C3.5.2`, `C8.1.2`, `C8.2.2`, `C9.3.10–14`, `C9.5.8`, `C10.4.13–22`) in JSON Schema + Rego gates plus static checks (`MCP-REF-01`, `MCP-SCHEMADEPTH-01`, `MCP-ELICIT-01`) ([Standards Alignment](references/STANDARDS-ALIGNMENT.md)) |
| **OWASP MLSVS & LLMSVS** *(Incubator projects)* | Shared verification ambition across classical ML pipelines (`MLSVS`) and LLM configurations/memory/agents (`LLMSVS V1–V8`) | `LLMSVS` adds ASVS-style LLM checklist items including online continual weight-learning drift (`V3`); `MLSVS` (`2023`) establishes OWASP ML trust/procurement project themes | Provides active, maintained, machine-verifiable schemas, Rego admission gates, and static model/MCP scanning across classic ML, LLM, and Pretraining (where `MLSVS` currently publishes a charter only) |
| **OWASP AI Exchange & LLM / Agentic / MCP Top 10** | Shared community taxonomy of `LLM01–10`, `MCP01–10`, and `ASI*` failure modes and runtime mitigations | Exhaustive open encyclopedia (`AI Exchange`), rapid community updates, and risk-ranked Top 10 threat lists | Wires those risk themes into blocking CI gates (`CP 4/7/8 ↔ CP 9`), Kubernetes `vLLM` Rego policies, and canonical `MCP09` hash-pinning checks |
| **OpenSSF *Visualizing Secure MLOps* (2025)** | Shared lifecycle stages (`CP 1–10` vs. 9 MLOps stages) and cryptographic supply-chain integrity goals | Deep live signing & provenance ecosystem built around **`SLSA`**, **`Sigstore`/`Cosign`/`Rekor`**, and OpenSSF supply-chain tooling | Adds `Evidence Pack` Draft 2020-12 schemas, `in-toto` v1 / `DSSE` wrapping, `Witness` Rego + private `Archivista` patterns, `CP 8 ↔ CP 9` digest enforcement, `Managed-API`, `KV Cache`, `E.1.8`, and a binary header scanner |
| **CSA MAESTRO & AARM** | Shared multi-agent threat modeling and runtime action authorization before tool execution | Deep **7-layer agentic threat modeling** (`MAESTRO L1–L7`) and formal **runtime action-auth specification** (`AARM R1–R9`) | Bridges `L1–L7` & `R1–R9` ([AARM](references/AARM-ALIGNMENT.md)) directly into `Evidence Pack` / Rego release gates, `MCP` scanning, and full-lifecycle data-to-SOC playbooks (`E.5`) |
| **Google SAIF** | Shared 6-pillar principles covering data protection, pipeline controls, supply chain, and runtime defense | Enterprise hyperscale platform architecture patterns from large-scale ML operations | Operationalizes those principles into concrete `CP 1–10` CI gates, `policies/k8s/` `vLLM` Rego rules, `E.5` SOC playbooks, and `Evidence Pack` contracts |
| **MITRE ATLAS** | Shared adversarial threat vocabulary mapped directly to pipeline validations and SOC alerts | Canonical adversary TTP/sub-technique matrix (`AML.T*`), kill-chain structure, and curated real-world AI incident case studies | Grounds `ATLAS` TTPs into enforceable release thresholds (`agentMisalignmentScore`, `redTeamPhasesCompleted`), static detections (`MODEL-*`, `MCP-*`), and SIEM rules |
| **NIST AI RMF / IR 8596 & ISO/IEC 42001 / 23894** | Shared lifecycle risk management (`Govern`/`Map`/`Measure`/`Manage`) and auditable accountability | Comprehensive organizational governance (`ISO 42001 Cl. 4–10`), `IR 8596` `CSF 2.0` Detect/Respond/Recover profiles, and socio-technical fairness/safety scopes | Connects management clauses to concrete CI/CD admission gates, Kubernetes policies, signed `Evidence Pack` (`in-toto`/`DSSE`) receipts, and `E.5` incident playbooks |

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
