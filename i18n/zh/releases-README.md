# 发布资产（Release Assets）

**《MLSecOps 参考模型与实践指南》**（MLSecOps Reference Model & Practical Guide）的源码归档、编译产物及文档。

对于新的 `v*.*.*` 发布版本，`.github/workflows/handbook-artifacts.yml` 会自动附加预构建的 **DOCX**（转换成功时还包括 **PDF**）以及 `HANDBOOK-SHA256SUMS.txt`；未附加二进制文件的历史 `v1.1.1`–`v1.3.0` 标签可使用 `python scripts/build-docx.py --render-mermaid` 在本地构建（参见 [README](../../README.zh.md#本地自行构建-docx)）。

## v1.5.0（当前版本）

| 项目 | 位置 |
|------|----------|
| 源码（ZIP） | [v1.5.0 archive](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.5.0.zip) |
| Markdown / Schemas / Policies / References / Scripts | 仓库根目录下的 `chapters-en/`、`schemas/`、`policies/`、`references/`、`scripts/`、`tests/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Zenodo DOI | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（概念 DOI；版本 DOI 将在存证后更新） |

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.5.0

---

## v1.4.0

| 项目 | 位置 |
|------|----------|
| 源码（ZIP） | [v1.4.0 archive](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.4.0.zip) |
| Markdown / Schemas / Policies / Scripts | 仓库根目录下的 `chapters-en/`、`schemas/`、`policies/`、`scripts/`、`tests/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Zenodo DOI | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（概念 DOI；版本 DOI 将在存证后更新） |

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.4.0

---

## v1.3.0

| 项目 | 位置 |
|------|----------|
| 源码（ZIP） | [v1.3.0 archive](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.3.0.zip) |
| Markdown | 仓库根目录下的 `chapters-en/` |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| 维护者 | https://mhsec.me |
| Zenodo DOI | [10.5281/zenodo.21206780](https://doi.org/10.5281/zenodo.21206780)（概念 DOI；版本 DOI 将在存证后更新） |

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.3.0

---

## v1.2.1

| 项目 | 位置 |
|------|----------|
| 源码（ZIP） | [v1.2.1 archive](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.1.zip) |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| Zenodo DOI | [10.5281/zenodo.21950241](https://doi.org/10.5281/zenodo.21950241) |

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.2.1

---

## v1.2.0

| 项目 | 位置 |
|------|----------|
| 源码（ZIP） | [v1.2.0 archive](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.2.0.zip) |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| Zenodo DOI | [10.5281/zenodo.21946726](https://doi.org/10.5281/zenodo.21946726) |

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.2.0

---

## v1.1.3

KV Cache 安全（2026-07-26）。

| 项目 | 位置 |
|------|----------|
| 源码（ZIP） | [v1.1.3 archive](https://github.com/MHaghighian/MLSecOps/archive/refs/tags/v1.1.3.zip) |
| 文档站点 | https://mhaghighian.github.io/MLSecOps/ |
| Zenodo DOI | [10.5281/zenodo.21611010](https://doi.org/10.5281/zenodo.21611010) |

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.1.3

---

## v1.1.2

安全设计 + 提示词注入防御架构（2026-07-25）。

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.1.2

---

## v1.1.1

社区评审 + Issue #1 格式恢复（2026-07-16）。

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.1.1

---

## v1.1.0

可追溯性与 OWASP AI Exchange 整合（2026-07-11）。

**发布页：** https://github.com/MHaghighian/MLSecOps/releases/tag/v1.1.0

---

## v1.0.1

Zenodo 归档标签 — 指南内容与 v1.0.0 完全一致。  
**DOI：** [10.5281/zenodo.21206781](https://doi.org/10.5281/zenodo.21206781)

## v1.0.0

首个稳定版本发布（2026-07-05）。曾随此标签发布可选的 DOCX/PDF 资产以供历史下载。

参见 [RELEASE_NOTES.md](RELEASE_NOTES.md) 与 [CHANGELOG.md](CHANGELOG.md)。
