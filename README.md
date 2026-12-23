# 🛡️ MLSecOps Reference Model & Practical Guide

> **🌐 Languages:** **English (Default)** · [فارسی (Persian)](README.fa.md) · [中文 (简体)](README.zh.md)

[![Status](https://img.shields.io/badge/status-stable-2563eb?style=flat-square)](CHANGELOG.md)
[![Version](https://img.shields.io/badge/version-v2.0.1-475569?style=flat-square)](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21206780.svg)](https://doi.org/10.5281/zenodo.21206780)
[![Documentation](https://img.shields.io/badge/docs-online-0ea5e9?style=flat-square)](https://mhaghighian.github.io/MLSecOps/)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-16a34a?style=flat-square)](LICENSE)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/15668/badge)](https://www.bestpractices.dev/projects/15668)
[![OpenSSF Baseline](https://www.bestpractices.dev/projects/15668/baseline)](https://www.bestpractices.dev/projects/15668)

**An open-source, executable engineering handbook for securing AI, ML, LLM, RAG, agentic, MCP, and distributed training systems across the full lifecycle.**

Traditional DevSecOps leaves gaps around training data, model artifacts, non-deterministic LLM/agent behavior, and runtime provenance. This guide extends your existing CI/CD and MLOps stack with a continuous **10-point control model (`CP 1–10`)**, machine-verifiable **Evidence Pack JSON Schemas**, **OPA/Conftest admission policies**, and **Secure-by-Design** blueprints — aligned primarily with **ISO/IEC 27090:2026**.

> **ℹ️ Independent community project:** This is an open-source reference model and practical guide — not a commercial product manual or an official OWASP, NIST, or ISO standard.

| | |
|---|---|
| 📖 **Read online** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) *(recommended — search, TOC, multilingual)* |
| 🏷️ **Latest release** | [v2.0.1](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1) · [EN / FA / ZH DOCX & PDF](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1) |
| ✍️ **Authors** | [Moslem Haghighian](https://github.com/MHaghighian) · [Arian Gharedaghi](https://github.com/ariangh001) · [mhsec.me](https://mhsec.me) |
| 📚 **Cite (DOI)** | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) · [CITATION.cff](CITATION.cff) |
| ✅ **Assurance** | [OpenSSF Best Practices Passing](https://www.bestpractices.dev/projects/15668) · [Baseline-2](https://www.bestpractices.dev/projects/15668) |

---

## ✨ What's Inside

Built for **security engineers, ML/MLOps teams, architects, and risk owners** who need enforceable controls rather than prose checklists:

1. **🔄 Lifecycle Control Model (`CP 1–10`)** — one continuous control thread from change initiation through training, release, runtime monitoring, and SOC.
2. **🚦 Digest-Bound Release Gates (`CP 4 / 7 / 8 ↔ CP 9`)** — blocking release decisions at CP 4, 7, and 8 (CP 7 blocking at Level 2+), cryptographically bound to the CP 8 digest at deployment admission (CP 9) to close the TOCTOU gap.
3. **🧩 Executable Evidence & Conformance** — Draft 2020-12 **`Evidence Pack`** schemas ([`schemas/`](schemas/README.md)), **`in-toto` v1 + DSSE + Witness / Archivista** provenance templates ([Guide](references/INTOTO-WITNESS-ARCHIVISTA.md) · [`policies/witness/`](policies/witness/README.md)), `MLS-*` Conformance Profile (`Levels 1–3`), OPA/Conftest & Kubernetes policies ([`policies/`](policies/README.md)), and a zero-dependency static scanner ([`scripts/`](scripts/README.md)).
4. **🏗️ Implementation Reference ([Appendix E](chapters-en/17-appendix-e-implementation-reference.md))** — architecture cards, decision matrices, playbooks, `E.1.8` distributed pretraining (`DDP`/`FSDP`/`RLHF`/`DPO`), `E.1.7` Docker Model Runner, and end-to-end **Secure-by-Design** blueprints (`E.7`).

![MLSecOps lifecycle control model — ten control points from change initiation through monitoring and release decisions](assets/diagrams/01-intro_02.png)

### Coverage Map

| Domain | Scope & Key Chapters |
|---|---|
| 🎯 **Threat Modeling & Scope** | Risk tiers, classic & autonomous AI threats · [Ch. 1](chapters-en/01-intro.md) · [Ch. 2](chapters-en/02-scope-risk-threat-model.md) |
| 🔐 **Data Security & Privacy** | Training data integrity, PII, augmentation confidentiality, Vector DB revocation |
| 📦 **AI / ML Supply Chain** | Model artifact formats, provenance, signing, Pickle/GGUF/ONNX checks · [Ch. 5](chapters-en/05-model-artifact-supply-chain.md) |
| ⚙️ **Pipeline & Release Gates** | Ten control points, Evidence Pack, CI/CD enforcement · [Ch. 6](chapters-en/06-pipeline.md) |
| 💬 **LLM & RAG Security** | AI gateways, guardrails, prompt injection, retrieval ACL, KV cache isolation · [Ch. 7](chapters-en/07-llm-rag-security.md) |
| 🤖 **Agentic AI & MCP** | Tool policies, Intent Gate, `MCP09` schema pinning, scoped execution · [Ch. 8](chapters-en/08-agentic-ai-security.md) |
| 📡 **Runtime, SOC & Mapping** | Telemetry, detection, incident response, threat/control/tool map · [Ch. 12](chapters-en/12-threat-control-tools-map.md) |
| 🏛️ **Governance & Kubernetes** | Maturity roadmap, `vLLM`/K8s workload hardening, compliance evidence · [Ch. 14](chapters-en/14-maturity-roadmap.md) · [Ch. 16](chapters-en/16-kubernetes-deployment-reference.md) |

> See [Chapter 1 — What this guide adds](chapters-en/01-intro.md#what-this-guide-adds-beyond-isoiec-27090-owasp-openssf-and-nist) for the full design rationale.

---

## 🚀 Start Reading

New here? Begin with [**Getting Started**](GETTING-STARTED.md) (terminology + learning paths) or browse the full [**Table of Contents**](chapters-en/TABLE-OF-CONTENTS.md).

| Role | Recommended Path |
|---|---|
| 👔 **Executive / Risk Owner** | [Ch. 1](chapters-en/01-intro.md) → [Ch. 2](chapters-en/02-scope-risk-threat-model.md) → [Ch. 14](chapters-en/14-maturity-roadmap.md) |
| 🛡️ **Security Engineer** | [Ch. 2](chapters-en/02-scope-risk-threat-model.md) → [Ch. 6](chapters-en/06-pipeline.md) → [Ch. 12](chapters-en/12-threat-control-tools-map.md) |
| ⚙️ **ML / MLOps Engineer** | [Ch. 6](chapters-en/06-pipeline.md) → [Ch. 5](chapters-en/05-model-artifact-supply-chain.md) |
| 🤖 **LLM / RAG / Agent Builder** | [Ch. 7](chapters-en/07-llm-rag-security.md) → [Ch. 8](chapters-en/08-agentic-ai-security.md) |
| 🏗️ **Production Rollout** | [Appendix E](chapters-en/17-appendix-e-implementation-reference.md) → [Ch. 6](chapters-en/06-pipeline.md) → [Ch. 16](chapters-en/16-kubernetes-deployment-reference.md) |

---

## 🧭 Standards Alignment

This guide builds **on top of** — and never replaces — authoritative international standards and community catalogs. Where threats and controls overlap, **`ISO/IEC 27090:2026`** serves as the primary technical baseline, cross-mapped to **`OWASP`**, **`MITRE ATLAS`**, **`CSA MAESTRO / AARM`**, **`OpenSSF`**, **`NIST`**, **`ISO/IEC 42001`**, and **`EU AI Act`**.

![MLSecOps Reference Model & Practical Guide — Complementary Technical Landscape](assets/diagrams/standards-comparison-en.png)

**Detailed mappings & evidence:** [Standards Alignment](references/STANDARDS-ALIGNMENT.md) · [CSA AARM Alignment](references/AARM-ALIGNMENT.md) · [in-toto / Witness / Archivista](references/INTOTO-WITNESS-ARCHIVISTA.md) · [Controlled Evaluation Benchmark](references/EVALUATION-BENCHMARK.md) · [ISO/IEC 27090 Cross-Reference](chapters-en/15-conclusion-appendix.md#appendix-isoiec-270902026-clause-cross-reference)

<details>
<summary><b>⚖️ Honest Strengths & Known Limitations</b></summary>

**Strongest areas:**
- Actionable CI/CD gate contracts (`CP 4 / 7 / 8 ↔ CP 9`) with machine-verifiable JSON Schemas and OPA/Conftest policies.
- Canonical `in-toto` v1 + DSSE envelopes, Witness policies, and private Archivista provenance storage patterns.
- Broad modern coverage: classic ML, `Managed-API`, `Pretraining-Distributed` (`DDP`/`FSDP`/`RLHF`/`DPO`), `KV Cache` isolation, Vector DB backup revocation, Docker Model Runner, and `MCP09` pinning.

**Known limitations:**
- **Independent open-source work:** not backed by a standards body or usable as a formal ISO/OWASP certification claim.
- **Controlled benchmark, not field telemetry:** [`scripts/eval_benchmark.py`](scripts/eval_benchmark.py) verifies deterministic synthetic CVE-class fixtures (`12/12` recall, `0/6` FPR, `7/7` policy accuracy), not multi-org production incident rates. Built-in scans complement — never replace — `ModelScan`, `Garak`, `Promptfoo`, `Kyverno`, or `Gitleaks`.
- **Copyright & mapping depth:** verbatim ISO/IEC clause text is never reproduced; Google SAIF / NIST AI 600-1 remain high-level thematic bridges.
- **Silicon manufacturing out of scope:** `E.1.8` covers self-managed GPU cluster security, not custom-silicon hardware fabrication.

</details>

**Referenced frameworks:** `ISO/IEC 27090:2026` · `ISO/IEC 42001` · `ISO/IEC 23894` · `ISO/IEC 27001/27002` · `MITRE ATLAS` · `NIST AI RMF` & `IR 8596` · `OpenSSF Secure MLOps (2025)` · `CSA MAESTRO` & `AARM` · [`OWASP AI Exchange`](https://owaspai.org/), `LLM Top 10 (2025)`, `AISVS (C1–C12)`, `Agentic / MCP`, `ML Top 10` · `EU AI Act`

---

## 📥 Downloads & Release Artifacts

Latest stable release: **[v2.0.1](https://github.com/MHaghighian/MLSecOps/releases/tag/v2.0.1)** · All releases: [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases)

| Edition / Asset | Links |
|---|---|
| 🌐 **Documentation Site** | [mhaghighian.github.io/MLSecOps](https://mhaghighian.github.io/MLSecOps/) *(EN / FA / ZH)* |
| 🇬🇧 **English Handbook** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1.pdf) · `chapters-en/` |
| 🇮🇷 **Persian Handbook (فارسی)** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-fa.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-fa.pdf) · `chapters-fa/` |
| 🇨🇳 **Chinese Handbook (中文)** | [`DOCX`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-zh.docx) · [`PDF`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/MLSecOps-Reference-Model-v2.0.1-zh.pdf) · `chapters-zh/` |
| 📦 **Source & Integrity** | [`v2.0.1 ZIP`](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.1.zip) · [`SHA256SUMS`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/SHA256SUMS) · [`Sigstore Bundle`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/SHA256SUMS.sigstore.json) · [`HANDBOOK-SHA256SUMS`](https://github.com/MHaghighian/MLSecOps/releases/download/v2.0.1/HANDBOOK-SHA256SUMS.txt) |

DOCX/PDF bundles and checksums are generated automatically on `v*.*.*` tags via [`.github/workflows/handbook-artifacts.yml`](.github/workflows/handbook-artifacts.yml). See [RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md) to verify Sigstore signatures.

---

## 🧪 Local Verification & Build

Verify schemas, Rego policies, scanner benchmark, and the full EN/FA/ZH MkDocs site locally:

```bash
python -m pip install -r requirements-pages.txt jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python scripts/ai_security_scan.py --mcp path/to/mcp.json --pins schemas/examples/evidence-pack.example.json --model path/to/models/
```

<details>
<summary><b>📄 Build DOCX locally from Markdown</b></summary>

```bash
pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py --render-mermaid
```

Outputs `dist/MLSecOps-Reference-Model-v{version}.docx` (version read from [CITATION.cff](CITATION.cff)). Supports `--render-mermaid`, `--reference`, `--output`, and `--skip-validate`. Uses **Pandoc** and `scripts/templates/reference.docx` (details in [scripts/templates/README.md](scripts/templates/README.md) · [RELEASING.md](RELEASING.md)).

</details>

Rule IDs (`MCP-*` / `MODEL-*`): [scripts/README.md](scripts/README.md) · Policy usage: [policies/README.md](policies/README.md).

---

## 🗂️ Repository Structure

```text
MLSecOps/
├── chapters-en/          # English handbook (Ch. 1–16, Appendix E, TOC)
├── chapters-fa/          # Persian handbook (فارسی)
├── chapters-zh/          # Simplified Chinese handbook (中文)
├── i18n/                 # Localized project docs (fa/, zh/)
├── assets/diagrams/      # Localized PNG diagrams & Mermaid sources (.mmd/.svg)
├── schemas/              # Evidence Pack, in-toto v1 & DSSE JSON Schemas + examples
├── policies/             # OPA/Conftest policies (Evidence Pack, k8s/, witness/)
├── references/           # Standards alignment, AARM, in-toto/Witness & benchmark docs
├── releases/             # Release note bodies & historical index
├── scripts/              # Build, verification & zero-dependency AI security scanner
├── tests/                # Unit tests for scanner & verification checks
├── GETTING-STARTED*.md   # Role-based reading paths (EN / FA / ZH)
├── CITATION.cff          # Machine-readable citation metadata (DOI)
├── CHANGELOG.md          # Full version history
└── .github/workflows/    # pages, handbook-artifacts, release, dependency-audit
```

---

## ❓ FAQ

| Question | Answer |
|---|---|
| **What is MLSecOps?** | Lifecycle security practices for AI/ML — extending DevSecOps to training data, models, LLMs, RAG, agents, and runtime. |
| **Is this an official OWASP, NIST, or ISO standard?** | No. It cross-maps those frameworks as an independent open-source guide (`CC BY-SA 4.0`). |
| **Where should I start?** | [Documentation site](https://mhaghighian.github.io/MLSecOps/), [Getting Started](GETTING-STARTED.md), or [Chapter 1](chapters-en/01-intro.md). |
| **How do I cite this work?** | Use the [Zenodo DOI](https://doi.org/10.5281/zenodo.21206780) or [CITATION.cff](CITATION.cff). |

---

## 🤝 Community, Citation & License

- **Feedback & contributions:** [Open an Issue](https://github.com/MHaghighian/MLSecOps/issues) · [Discussions](https://github.com/MHaghighian/MLSecOps/discussions) · [CONTRIBUTING.md](CONTRIBUTING.md)
- **Governance & policies:** [GOVERNANCE.md](GOVERNANCE.md) · [DESIGN.md](DESIGN.md) · [DCO.md](DCO.md) · [SECURITY.md](SECURITY.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [CHANGELOG.md](CHANGELOG.md)
- **License:** [CC BY-SA 4.0](LICENSE)

```text
Haghighian, M., & Gharedaghi, A. (2026). MLSecOps Reference Model & Practical Guide (v2.0.1).
Zenodo. https://doi.org/10.5281/zenodo.21206780
```
