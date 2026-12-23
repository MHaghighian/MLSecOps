# Release Notes

Official releases: [GitHub Releases](https://github.com/MHaghighian/MLSecOps/releases)

---

## v2.0.1 — 2026-12-23

**Persian Documentation Rewrite + README & CI Streamlining** — patch release polishing prose across all 46 Persian (`fa`) documentation files into fluent, idiomatic technical Persian, removing duplicate Markdown comparison tables from EN/FA/ZH READMEs (keeping the localized comparison diagrams), and streamlining repository CI workflows.

**DOI:** concept [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (version DOI updates after Zenodo deposit)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.1.zip) |
| Documentation Site (EN / FA / ZH) | https://mhaghighian.github.io/MLSecOps/ |
| Maintainer | https://mhsec.me |
| Word / PDF | Attached via Handbook Artifacts workflow on release tags (or `python scripts/build-docx.py --render-mermaid --lang all --pdf`) |

### Highlights

- **Fluent Persian (`fa`) rewrite across 46 files:** completely reworked literal translations into natural Persian engineering prose across `README.fa.md`, `GETTING-STARTED.fa.md`, `chapters-fa/01–17`, `TABLE-OF-CONTENTS.md`, `references/fa/`, `policies/fa/`, `schemas/fa/`, `scripts/`, and `i18n/fa/` with zero broken links/anchors and intact Mermaid/code parity.
- **Cleaner READMEs (EN / FA / ZH):** removed the two redundant Markdown comparison tables in favor of the localized comparison PNG diagrams and direct references to `STANDARDS-ALIGNMENT.md` and `AARM-ALIGNMENT.md`.
- **Streamlined CI:** removed `dco.yml` and `docs-check.yml` PR gate workflows and updated `CONTRIBUTING.md` / `DCO.md` (keeping `pages.yml`, `handbook-artifacts.yml`, `release.yml`, and `dependency-audit.yml`).

---

## v2.0.0 — 2026-11-29

**ISO/IEC 27090:2026 Primary Baseline + `MLS-*` Conformance Profile + `in-toto` / DSSE / Witness / Archivista + Pretraining (`E.1.8`) + Static Scanner & Controlled Benchmark** — elevates **ISO/IEC 27090:2026** as the primary technical AI security baseline, introduces the machine-verifiable `MLS-*` Conformance Profile (`Levels 1–3`, including `MLS-AG-03`) with clause-level cross-walks (`OWASP AISVS v1.01 & 1.02-dev C1–C12 + Appendix C`, `CSA MAESTRO L1–L7`, `ISO/IEC 42001`, `NIST AI RMF`, `MITRE ATLAS`), integrates granular AISVS verification controls across schema/Rego/MCP scanning (`MCP-REF-01`, `MCP-SCHEMADEPTH-01`, `MCP-ELICIT-01`), wraps Evidence Packs in `in-toto` Statement v1 + **DSSE (`application/vnd.in-toto+json`)** alongside **Witness** & **Archivista** provenance workflows, adds distributed pretraining & RLHF/DPO cluster coverage (`Appendix E.1.8`), and ships the hardened `scripts/ai_security_scan.py` static scanner + deterministic `scripts/eval_benchmark.py` benchmark.

**DOI:** concept [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (version DOI updates after Zenodo deposit)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v2.0.0.zip) |
| Markdown / Schemas / Policies / References / Scripts | `chapters-en/`, `schemas/`, `policies/`, `references/`, `scripts/`, `tests/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Maintainer | https://mhsec.me |
| Word / PDF | Attached via Handbook Artifacts workflow on release tags (or `python scripts/build-docx.py --render-mermaid`) |

### Highlights

- **ISO/IEC 27090:2026 primary standards elevation:** aligns threats, compromises, tradeoffs (`Clauses 5–7`, `Annexes A–C`), and chapters primarily to ISO/IEC 27090:2026 while positioning OWASP AI Exchange as an open implementation companion and adding an honest framework comparison + limitations section to `README.md`
- **Formal Conformance Profile (`MLS-*`) & OWASP AISVS (`v1.01` / `1.02-dev`) Integration (`references/STANDARDS-ALIGNMENT.md`):** Levels 1–3 control IDs (`MLS-CP-*`, `MLS-DT-*`, `MLS-SC-*`, `MLS-AG-01`–`03`, `MLS-RT-*`, `MLS-TR-*`) enforced via JSON Schema & Rego (post-quantization evaluation `C3.2.2`, RL reward-hacking check `C3.5.2`, fail-closed PDP timeouts `C9.5.8`, pinned skills `C9.3.10`–`14`, immutable RAG ACL metadata `C8.1.2`, embedding quarantine `C8.2.2`, bound MCP launch configs `C10.4.22`, secretless elicitation `C10.4.18`, sender-constrained tokens `C10.3.5`), plus clause-level tables for `OWASP AISVS v1.01 & 1.02-dev (C1–C12 + Appendix C)`, `CSA MAESTRO (L1–L7)`, `MITRE ATLAS`, `ISO/IEC 42001`, and `NIST AI RMF`
- **`in-toto` v1, DSSE, Witness & Archivista (`schemas/` + `policies/witness/` + `references/INTOTO-WITNESS-ARCHIVISTA.md`):** `mlsecops-attestation.v1.schema.json`, `dsse-envelope.v1.schema.json`, `--emit-intoto` / `--emit-dsse`, DSSEv1 PAE helper, Base64 OPA Rego Witness policy template (`git`, `material`, `product`, `command-run`), and private Archivista GraphQL/upload provenance patterns
- **Distributed Pretraining & Alignment (`Appendix E.1.8`):** `Pretraining-Distributed` scope and `trainingClusterConfig` enforcing collective fabric isolation (`NCCL`/`RoCE`), worker attestation, signed intermediate checkpoints, RLHF/DPO preference provenance, gradient clipping, reward-model hacking verification, and SFT-to-DPO validation gates
- **Deepened static scanner, K8s/Rego gates & controlled benchmark (`scripts/eval_benchmark.py`):** Pickle VM stack/memo disassembly (`CVE-2025-10157`), ZIP differential/CRC checks (`CVE-2025-1945`/`CVE-2025-10156`), bounded GGUF KV SSTI (`CVE-2024-34359`), varint ONNX traversal (`CVE-2024-5187`), Unicode/NFKC/SSRF/MCP09/`$ref`/depth/elicitation checks (`MCP-REF-01`, `MCP-SCHEMADEPTH-01`, `MCP-ELICIT-01`), hardened `policies/k8s/inference_workload.rego`, and reproducible controlled evaluation (`12/12` recall, `0/6` FPR, `7/7` policy accuracy)
- **Multilingual editions (Persian + Simplified Chinese):** complete lossless `chapters-fa/` / `chapters-zh/` handbooks, `README.fa.md` / `README.zh.md`, `i18n/` project docs, and multi-language MkDocs GitHub Pages (EN default)

---

## v1.4.0 — 2026-11-25

**Reference Model identity + Policy-as-Code + Evidence Pack schema + Static Scanner** — positions the project as an independent **MLSecOps Reference Model & Practical Guide**, adds CycloneDX 1.6/1.7 Evidence Pack schemas (`schemas/`), OPA/Conftest policies (`policies/` + `policies/k8s/`), a zero-dependency static MCP/model header scanner (`scripts/ai_security_scan.py` + `tests/`), documents Vector DB backup/snapshot revocation and Docker Model Runner (`E.1.7`), automates CI schema/Conftest/QA verification and DOCX/PDF release artifacts, and aligns docs/links/diagrams across the repository.

**DOI:** concept [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (version DOI updates after Zenodo deposit)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.4.0.zip) |
| Markdown / Schemas / Policies / Scripts | `chapters-en/`, `schemas/`, `policies/`, `scripts/`, `tests/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Maintainer | https://mhsec.me |
| Word / PDF | Attached via Handbook Artifacts workflow on release tags (or `python scripts/build-docx.py --render-mermaid`) |

### Highlights

- **Reference Model identity:** unified framing and `Operational & scope notes` across `README.md`, `GETTING-STARTED.md`, `GOVERNANCE.md`, `DESIGN.md`, `SECURITY.md`, `CITATION.cff`, `mkdocs.yml`, and Ch.1–Ch.17 (out-of-scope `promotion/` removed; Search Console assets moved under `.github/seo/`)
- **Machine-readable Evidence Pack (`schemas/`):** Draft 2020-12 JSON Schema (`CycloneDX 1.6`/`1.7`, conditional `Managed-API` vs self-hosted/`Agentic-MCP` constraints, `dataProvenance`, `localRunnerConfig`, `runtimeTelemetry`) + `Agentic-MCP` and `Managed-API` example packs
- **Executable OPA/Conftest Policy-as-Code (`policies/`):** fail-closed rules (`CP4`/`CP7`/`CP8`/`CP9` SHA-256 digest bind, quantitative `agentMisalignmentScore`/`redTeamPhasesCompleted`, CycloneDX component hashes, `MCP09`/SSRF/cleartext/`ASI02`/`ASI06`/`ASI07` `delegationDepthMax`) + Kubernetes inference workload & `Service` hardening (`policies/k8s/`) verified via `conftest verify`
- **Zero-dependency static MCP & model scanner (`scripts/ai_security_scan.py` + `tests/`):** ZWNJ-preserving Unicode/Bidi & NFKC scan, MCP tool poisoning, unpinned runners (`npx`/`uvx`/`bunx`/`pnpx`/`pipx`/`docker`), canonical `tools/list` SHA-256 pinning, VM stack+memo `pickletools` disassembly (`CVE-2025-10157`), ZIP polyglots/LFH diffs/CRC-32 anomalies (`CVE-2025-1945`/`CVE-2025-10156`), bounded GGUF KV walk (`CVE-2024-34359`), varint ONNX traversal (`CVE-2024-5187`), NumPy `.npy` object arrays, and Safetensors offset integrity
- **Technical coverage updates:** Vector DB backup/snapshot revocation (Ch.4/Ch.7), Docker Model Runner OCI cards (`Ch.5` / `E.1.7` / `Ch.12` / `Ch.16`), `E.4` YAML↔JSON mapping, and diagram/link/dark-mode Mermaid strict fixes
- **CI & release integrity:** SHA-256-pinned Conftest (`v0.71.1`), schema checks, and `scripts/verify_repo.py` in `docs-check.yml`, `pip-audit` dependency auditing, draft-safe `handbook-artifacts.yml`, and expanded `generate_release_manifest.py`

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.3.0 — 2026-10-22

**NIST Cyber AI Profile + integrity** — Secure-theme mapping from NIST IR 8596 (iprd) across governance, supply chain, NHI, SOC/IR; release-gate wording normalized (CP 4/7/8 + integrity CP9); OpenSSF Passing / baseline-2; Dependabot disabled.

**DOI:** concept [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (version DOI updates after Zenodo deposit)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.3.0.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Maintainer | https://mhsec.me |
| Word (optional) | `python scripts/build-docx.py --render-mermaid` |

### Highlights

- NIST IR 8596 Cyber AI Profile (Secure) excerpts mapped in Ch.5 / 8 / 10 / 11 / 15
- Release decisions at CP 4, 7, 8; mandatory integrity checkpoint at CP 9 (kept separate)
- Getting Started terms + role paths; Level 1 vs Level 2+ baselines; E.2 order + filled Evidence Pack sample
- NeMo Guardrails vs Llama Guard vs Hub LlamaGuard7B clarified (Ch.12)
- OpenSSF Best Practices Passing + baseline-2; Dependabot removed

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.2.1 — 2026-08-15

**Diagram restore** — inline Mermaid fences restored from `assets/diagrams/source/*.mmd` alongside PNG fallbacks (29 diagrams); Mermaid rendering enabled on MkDocs GitHub Pages. Appendix E `_10`–`_21` remain SVG/PNG-first.

**DOI:** [10.5281/zenodo.21950241](https://doi.org/10.5281/zenodo.21950241) · concept DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) (always resolves to latest)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.1.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Maintainer | https://mhsec.me |
| Word (optional) | `python scripts/build-docx.py --render-mermaid` |

### Highlights

- Restore 29 inline Mermaid diagrams from `assets/diagrams/source/*.mmd`
- PNG kept under each diagram for GitHub/Word reliability
- MkDocs Pages Mermaid render (`mermaid@10` + init script)
- Appendix E Examples A–D `_10`–`_21` stay SVG/PNG-first

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.2.0 — 2026-08-15

**Example C secure-by-design hardening** — Appendix E self-hosted serving platform deepened with researched controls (gateway authZ, prefix-cache trust boundary, fail-closed admit, MIG/MPS/LeftoverLocals accuracy) and regenerated diagrams.

**DOI:** [10.5281/zenodo.21946726](https://doi.org/10.5281/zenodo.21946726) · [record](https://zenodo.org/records/21946726) (concept DOI [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780) always resolves to latest)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.0.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Maintainer | https://mhsec.me |
| Word (optional) | `python scripts/build-docx.py --render-mermaid` |

### Highlights

- Example C: caller→engine authN + gateway authZ; engine key ≠ tenant PEP
- Prefix cache: gateway-overwritten **stable** `cache_salt` (vLLM ≥ 0.9.0 / CVE-2025-46570); omit salt ⇒ global share
- Safetensors allowlist; ModelScan for legacy formats; fail-closed Kyverno + HA
- MIG K8s vs VM wording; MPS not isolation; LeftoverLocals NVIDIA nuance
- Regenerated Example C diagrams `_16`–`_18`

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.3 — 2026-07-26

**KV Cache security** — Ch.7 section on inference KV privacy (reconstruction vs side-channel), `CAG`, and Emerging KV-Cloak-class controls; maintainer site [mhsec.me](https://mhsec.me) on the documentation site.

**DOI:** [10.5281/zenodo.21611010](https://doi.org/10.5281/zenodo.21611010) · [record](https://zenodo.org/records/21611010)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.3.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Maintainer | https://mhsec.me |
| Word (optional) | `python scripts/build-docx.py --render-mermaid` |

### Highlights

- KV Cache primer + threat classes (direct reconstruction / PromptPeek) + control maturity table
- `CAG` treated as durable sensitive KV; baseline = tenant isolation + cleanup
- Docs social/home link to mhsec.me

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.2 — 2026-07-25

**Secure by design + prompt-injection architecture** — L0–L3 design-level prompt-injection defenses; Secure by design defaults across Ch.1/4/7/8 ([PR #5](https://github.com/MHaghighian/MLSecOps/pull/5)); tool maturity labels; Pages/sitemap host fix after account rename.

**DOI:** [10.5281/zenodo.21575124](https://doi.org/10.5281/zenodo.21575124) · [record](https://zenodo.org/records/21575124)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.2.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Word (optional) | `python scripts/build-docx.py --render-mermaid` |

### Highlights

- Secure by design: assume-injection, authorization outside the model, credential insulation, intra-tenant vector RLS, zero-egress rendering (EchoLeak / `CVE-2025-32711`), delegated/NHI agent identity
- Prompt injection defenses L0–L3 (filters → Dual-LLM / CaMeL / IFC-style patterns)
- Tool maturity labels (`Mature` / `Emerging` / `Research/Lab`) in Ch.11–12
- GitHub Pages URLs pointed at `mhaghighian.github.io`

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.1 — 2026-07-16

**Community review + Issue #1 format restore** — citation and content fixes from [PR #3](https://github.com/MHaghighian/MLSecOps/pull/3); per-section `References / Source mapping` blocks restored; PDF/DOCX no longer attached to releases.

**DOI:** [10.5281/zenodo.21399100](https://doi.org/10.5281/zenodo.21399100) · [record](https://zenodo.org/records/21399100)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.1.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |
| Word (optional) | `python scripts/build-docx.py --render-mermaid` |

### Highlights

- Restored Issue #1 `### References / Source mapping` blocks (keeping corrected IDs from PR #3)
- Community review: ATLAS/OWASP citation fixes, scope and Evidence Pack clarifications
- AARM alignment page; GUIDE-SUMMARY removed from public site
- Releases ship source + docs site only (no pre-built PDF/DOCX)

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.1.0 — 2026-07-11

**DOI:** [10.5281/zenodo.21302157](https://doi.org/10.5281/zenodo.21302157) · [record](https://zenodo.org/records/21302157)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.0.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |

### Highlights

- **Traceability convention** (Ch.15) — four content types: frameworks, implementation guidance, author opinion, emerging/research
- **`References / Source mapping`** on every major section (`##`) in Chapters 1–17
- **OWASP AI Exchange** — complementary taxonomy and permalinks where topics align (not a full duplicate)
- **Ch.1** — reader value proposition, guide at a glance, Exchange positioning
- **MITRE ATLAS** mapping audit and Appendix B sync
- **Ch.13** — CVE-2025-68664 added to LangChain deserialization case study

Full change history: [CHANGELOG.md](CHANGELOG.md).

---

## v1.0.1 — 2026-07-05

**Zenodo archival release** — identical guide content to v1.0.0.

**DOI:** [10.5281/zenodo.21206781](https://doi.org/10.5281/zenodo.21206781) · [Zenodo record](https://zenodo.org/records/21206781)

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.0.1.zip) |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |

---

## v1.0.0 — 2026-07-05

**MLSecOps Practical Reference Guide** — first stable release.

### Downloads

| Format | Link |
|--------|------|
| Source (ZIP) | [Source code (zip)](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.0.0.zip) — auto-generated by GitHub |
| Markdown | `chapters-en/` in this repository |
| Site | https://mhaghighian.github.io/MLSecOps/ |

Historical note: v1.0.0 also published optional DOCX/PDF assets; from **v1.1.1** onward, printable editions are built locally with `scripts/build-docx.py`.

### Highlights

- Ten lifecycle **control points** and **release decision** model (Ch.6)
- LLM, RAG, Agent, MCP, Shadow AI, SOC, and governance (Ch.7–11)
- Threat / control / tool mapping (Ch.12)
- Case studies and maturity roadmap (Ch.13–14)
- Production checklists and appendices (Ch.15)
- Kubernetes deployment reference (Ch.16)
- **Appendix E:** Implementation Reference — architecture cards, templates, playbooks

### Citation

See [CITATION.cff](CITATION.cff) or the **Cite this work** section in [README.md](README.md).

Full change history: [CHANGELOG.md](CHANGELOG.md).
