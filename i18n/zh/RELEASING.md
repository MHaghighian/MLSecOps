# 发布《MLSecOps 参考模型与实践指南》

供维护者发布 **v1.5.0** 及后续版本的检查清单。

**当前版本：** v1.5.0 (2026-11-27)

当推送 `v*.*.*` 标签或通过 **Handbook Artifacts** 工作流（`.github/workflows/handbook-artifacts.yml`）的 `workflow_dispatch` 触发时，该工作流会自动附加预构建的 **DOCX**（以及在转换成功时附加 **PDF**）。如有需要，读者仍可使用 `scripts/build-docx.py --render-mermaid` 在本地构建。

### 发布完整性（新官方发布必需）

1. 若已配置 GPG，优先创建附注**签名**标签：`git tag -s vX.Y.Z -m "…"`。  
2. 为已打标签的目录树生成 `SHA256SUMS`：

```bash
python scripts/generate_release_manifest.py -o SHA256SUMS
```

3. 对清单签名（维护者 GPG **或**在 Create Release 工作流中使用 cosign）：

```bash
gpg --detach-sign -a SHA256SUMS
# → SHA256SUMS.asc
```

4. 将 `SHA256SUMS` + 签名附加到 GitHub Release。  
5. 读者可参照 [RELEASE-INTEGRITY.md](RELEASE-INTEGRITY.md) 进行验证。

**Create Release** 工作流在发布时会自动生成 `SHA256SUMS` 及 cosign 无密钥签名。

---

## v1.5.0 发布检查清单

### 发布前（内容与验证）

- [x] `ISO/IEC 27090:2026` 主要标准提升、`MLS-*` 一致性配置文件（`references/STANDARDS-ALIGNMENT.md`）、`in-toto` v1 / DSSE / Witness / Archivista（`schemas/`、`policies/witness/`、`references/INTOTO-WITNESS-ARCHIVISTA.md`）、`Pretraining-Distributed`（`E.1.8`）、加固版 `scripts/ai_security_scan.py` 以及受控基准测试（`scripts/eval_benchmark.py` / `references/EVALUATION-BENCHMARK.md`）
- [x] 版本字符串已同步至 `v1.5.0`（`CITATION.cff`、`mkdocs.yml`、`.github/prepare_pages.py`、各文档及章节）
- [ ] 在打标签前运行 `python scripts/verify_repo.py --require-conftest --with-mkdocs` 并确认 `ai_security_scan.py` 无任何告警发现

### Git

- [ ] 推送带有 DCO 签名的 `main` 提交（`git push origin main`）
- [ ] `git tag -s v1.5.0 -m "MLSecOps Reference Model & Practical Guide v1.5.0"`
- [ ] `git push origin v1.5.0`

### GitHub Release

1. 基于标签 **v1.5.0** 创建发布（完整性资产通过 Create Release 工作流生成；指南手册 DOCX/PDF 通过 Handbook Artifacts 工作流附加至草稿）
2. 标题：**MLSecOps v1.5.0 — MLSecOps Reference Model & Practical Guide**
3. 正文：[releases/v1.5.0-RELEASE-BODY.md](v1.5.0-RELEASE-BODY.md)
4. 验证草稿 Release 中的 `SHA256SUMS` + `SHA256SUMS.sigstore.json` 及指南手册资产，然后点击 **Publish release**。

### Zenodo

1. 在发布 Release 时通过 GitHub Webhook 自动触发
2. 若生成新的归档记录，将版本 DOI 同步至 README / CITATION

### 发布后

- [ ] 验证 GitHub Pages（Mermaid + PNG）
- [ ] 确认发布 URL 可访问

---

## GitHub SEO（可发现性）

基于 GitHub 与 Google 索引最佳实践。每个仓库配置一次；重大发布后刷新。

### 1. 仓库名称

| 当前名称 | 状态 |
|---------|--------|
| `MLSecOps` | 良好 — 简短易读，主关键词与项目品牌一致 |

除非品牌变更，否则不要重命名。完整标题 **MLSecOps Reference Model & Practical Guide** 展示于 README、Pages 与 Release 中。

### 2. About（Settings → General）

复制粘贴至 **Description**（以主关键词开头；约 12 个英文词）：

```text
MLSecOps Reference Model & Practical Guide — open-source AI and ML security architecture.
```

**Website：**

```text
https://mhaghighian.github.io/MLSecOps/
```

### 3. Topics（Settings → General → Topics）

全部添加（GitHub 最多允许 20 个）：

```text
mlsecops
ai-security
llm-security
machine-learning-security
devsecops
mlops-security
cybersecurity
owasp
secure-ai
rag-security
agentic-ai
supply-chain-security
nist-ai-rmf
mitre-atlas
open-source
documentation
kubernetes
```

### 4. README（已在仓库中完成）

- [x] 富含关键词的开篇段落（`MLSecOps`、AI 安全、LLM、RAG、DevSecOps）
- [x] 官方链接表（Pages、仓库、Release、DOI）
- [x] 涵盖主题 + FAQ 章节
- [x] 描述性图片替代文本（alt text）
- [x] 推广用的分享/反向链接说明

### 5. GitHub Pages（Google 索引）

- [x] 站点已上线：https://mhaghighian.github.io/MLSecOps/
- [x] `mkdocs.yml` 中的 `site_description`（Google meta 描述）
- [x] Pages 部署时生成 `robots.txt` + `sitemap.xml`
- [x] Google Search Console HTML 标签钩子（`inject_google_verification.py`）

#### Google Search Console 配置

1. **资源类型（Property type）：** 网址前缀（URL prefix，而非网域 Domain）
2. **网址（URL）：** `https://mhaghighian.github.io/MLSecOps/`
3. **验证方法：** HTML 标记（HTML tag）
4. Google 会显示类似如下内容：
   ```html
   <meta name="google-site-verification" content="YOUR_CODE_HERE" />
   ```
5. **仅**将 `YOUR_CODE_HERE`（即 `content` 的值）粘贴到以下**任一**位置：
   - **方案 A（推荐）：** GitHub → Settings → Secrets → Actions → `GOOGLE_SITE_VERIFICATION`
   - **方案 B：** 编辑 `.github/seo/google-site-verification.code`（仅第一行）并推送
6. 重新运行 **Deploy GitHub Pages** 工作流（或推送到 `main`）
7. 在 Search Console 中点击 **验证（Verify）**
8. 提交站点地图：`https://mhaghighian.github.io/MLSecOps/sitemap.xml`
9. 网址检查（URL Inspection） → 首页 → **请求编入索引（Request indexing）**

注意：你无法将 `github.com/MHaghighian/MLSecOps` 添加到 Search Console（非你自己的域名）。仅使用 **GitHub Pages URL**。

### 6. Star、Watch 与 Fork（社交证明）

GitHub 排名部分取决于社区互动度。可通过以下渠道推广：

| 渠道 | 建议发帖角度 |
|---------|---------------------|
| LinkedIn | MLSecOps 实践指南 — LLM/RAG/智能体安全 + 生命周期控制 |
| Dev.to / Medium | 链接至第 7 章或附录 E 的教程风格文章 |
| Reddit | r/cybersecurity、r/MachineLearning、r/netsec（遵守版规） |
| OWASP 社区 | AI 安全 / LLM Top 10 讨论串 — 规范引用，切勿刷屏 |
| Hacker News | `Show HN: MLSecOps Practical Reference Guide`（准备就绪后发布一次） |
| GitHub Discussions | 发布版本公告并附带 Pages 与源码链接 |

优质内容驱动 Star 增长；适当推广放大可发现性。

### 7. 发布后 SEO 检查

每次发布后：

- [ ] 更新 README 版本徽章与下载链接
- [ ] 发布 GitHub Release（标签有助于索引）
- [ ] Zenodo 版本 DOI（发布后铸造；在此之前引用概念 DOI 10.5281/zenodo.21206780）
- [ ] 在 Search Console 中为 Pages 首页重新请求编入索引
- [ ] 发布一篇附带 Pages 链接（而不仅是仓库链接）的公告帖

---

## 版本号规范

| 标签 | 含义 |
|-----|---------|
| `v1.0.0` | 首个稳定公开版本（冻结内容范围） |
| `v1.1.0` | 按节可追溯性、映射审计、Exchange 整合、引言清晰度提升 |
| `v1.1.1` | 社区评审修复、Issue #1 格式恢复、不再打包 PDF/DOCX |
| `v1.1.2` | 安全设计（第 1/4/7/8 章）、PI L0–L3 防御、工具成熟度标签 |
| `v1.1.3` | KV Cache 安全（第 7 章）、CAG/KV-Cloak 说明、文档站点添加 mhsec.me |
| `v1.2.0` | 示例 C 安全设计加固（authZ、cache_salt、MIG/MPS/LeftoverLocals） |
| `v1.2.1` | 恢复内联 Mermaid 图表 + MkDocs Mermaid 渲染 |
| `v1.3.0` | NIST Cyber AI Profile (IR 8596 iprd) 映射、发布门禁/隐私/导航完整性、OpenSSF baseline-2 |
| `v1.4.0` | 参考模型与实践指南定位、CycloneDX 1.6/1.7 Evidence Pack Schema（`schemas/`）、OPA/Conftest 策略（`CP4`/`CP7`/`CP8`/`CP9` + `policies/k8s/`）、零依赖静态 MCP/模型扫描器（`scripts/ai_security_scan.py` + `tests/`）、DMR/向量数据库撤销、加固 CI/QA/发布工作流 |
| `v1.5.0` | ISO/IEC 27090:2026 主要基线、`MLS-*` 一致性配置文件 + OWASP AISVS/MAESTRO/ISO 42001/ATLAS 交叉映射、`in-toto` v1 + DSSE + Witness + Archivista、`Pretraining-Distributed`（`E.1.8`）、深化的 Pickle/GGUF/ZIP/ONNX/MCP09 扫描器，以及受控基准测试（`eval_benchmark.py`） |
| `v2.0.0` | 生命周期模型或重大结构变更 |

每次发布均须记录在 [CHANGELOG.md](CHANGELOG.md) 中。

---

## 构建 Word/PDF（CI 默认；本地可选）

```bash
# From repository root
python scripts/build-docx.py --render-mermaid
# Output: dist/MLSecOps-Reference-Model-v1.5.0.docx
```

构建使用 Pandoc 与 Word **参考模板**（`scripts/templates/reference.docx`，或从 v1.0.0 Release DOCX 自动下载）。图表 PNG 取自 `assets/diagrams/`；缺失的 PNG 可通过 `--render-mermaid` 从 `assets/diagrams/source/*.mmd` 渲染生成。如需 PDF，可从 Word 或 Pandoc 导出。请勿将大型二进制文件提交到 `main`。

---

## 通用发布前检查（任意版本）

- [ ] 除非计划用于下一个次版本/主版本，否则不新增章节
- [ ] 审查 [GETTING-STARTED.md](../../GETTING-STARTED.zh.md) 中基于角色的路径
- [ ] 更新 [SECURITY.md](SECURITY.md) 受支持版本表
