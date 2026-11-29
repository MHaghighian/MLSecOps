# 为 MLSecOps 参考模型与实践指南做贡献

感谢您帮助改进面向全生命周期 AI 安全的开源**实践参考**。

## 开始之前

- 阅读 [README.zh.md](../../README.zh.md) 和 [GETTING-STARTED.zh.md](../../GETTING-STARTED.zh.md)  
- 查看 [CHANGELOG.md](CHANGELOG.md) —— 当前发布版本为 **v2.0.0**  
- 除非已在 Issue 中讨论过，否则优先提交内容修正、映射完善、可追溯性改进、案例研究以及附录 E 增强，而非新增整章内容  

## 如何贡献

### 报告问题

1. 搜索[现有 Issue](https://github.com/MHaghighian/MLSecOps/issues)  
2. 提交 Issue 并说明：章节、小节、预期内容与实际内容  
3. 如有想法或建议，请使用 [Discussions](https://github.com/MHaghighian/MLSecOps/discussions)  

### 提交 Pull Request

1. Fork 本仓库  
2. 创建分支：例如 `fix/chapter-6-typo` 或 `docs/readme-clarity`  
3. 编辑 `chapters-en/` 下的 Markdown 文件（或仓库根目录的项目文档）  
4. 保持 PR 聚焦——尽量每个 PR 只处理一个主题  
5. 为事实性陈述注明对应的章节与出处  
6. 使用 DCO 签署每一次提交（`git commit -s`）——详见 [DCO.md](DCO.md)  
7. 在发起 PR 前先在本地运行下方的检查命令  

## 开发者原创声明（DCO）

所有提交**必须**包含 `Signed-off-by` 行。详情参见 [DCO.md](DCO.md)。

## 依赖项（我们如何选择、获取与跟踪）

本项目以文档为核心。直接语言依赖极少，并在仓库内声明：

| 文件 | 用途 | 获取方式 | 跟踪方式 |
|------|---------|--------------|-------------|
| [requirements-pages.txt](../../requirements-pages.txt) | MkDocs 站点构建（CI + 本地） | `pip install -r …` | 在 git 中跟踪；通过 PR 手动升级 |
| [scripts/requirements-docx.txt](../../scripts/requirements-docx.txt) | 可选 DOCX 导出 | `pip install -r …` | 在 git 中跟踪；通过 PR 手动升级 |
| [`.github/workflows/`](../../.github/workflows/) 中的 GitHub Actions | CI/CD | Action marketplace | 在工作流 PR 中固定/升级 action 版本 |

我们优先选择来自 PyPI 的版本固定或限定范围的 FLOSS 软件包。引入新依赖需要在 PR 中附上简短理由。我们不会将无关的 AI 安全扫描器代码树打包引入（vendor）本指南仓库。

## 构建说明

**读者**无需构建任何内容：可直接访问[文档站点](https://mhaghighian.github.io/MLSecOps/)或浏览 `chapters-en/`。

**维护者 / 贡献者**（站点构建与完整 QA 验证）：

环境要求：Python 3.12+、pip，以及用于 OPA Rego 求值的可选工具 [Conftest](https://www.conftest.dev/)（CI 中使用 `v0.71.1`）。

```bash
python -m pip install -r requirements-pages.txt check-jsonschema jsonschema pyyaml beautifulsoup4
conftest verify --policy policies
python scripts/verify_repo.py --require-conftest --with-mkdocs
python -m unittest discover -s tests
python scripts/ai_security_scan.py --mcp schemas/examples/evidence-pack.example.json --pins schemas/examples/evidence-pack.example.json --fail-on HIGH
```

`scripts/verify_repo.py` 会验证工作流 YAML、UTF-8 编码（`.py`/`.rego`/`.json`/`.js` 无 BOM）、`CITATION.cff` ↔ `mkdocs.yml` ↔ `prepare_pages.py` 版本同步、严格 Draft 2020-12 JSON Schema 及反例测试用例（含日历 RFC-3339 日期检查）、所有章节的 YAML/JSON/Mermaid 一致性、发布清单文件覆盖率、Python 单元测试、扫描器冒烟检查、Conftest 通过/失败测试夹具，以及对 `site/` HTML 的单遍死链/锚点审计。具体 CI 作业定义参见 `.github/workflows/docs-check.yml`，CLI 详情参见[脚本 README](../../scripts/README.md)。

可选项（Word 导出）——运行 `scripts/build-docx.py` 还需要安装 [Pandoc](https://pandoc.org/)：

```bash
python -m pip install -r scripts/requirements-docx.txt
python scripts/build-docx.py
```

## 内容指南

### 写作风格

- 清晰、专业的英语  
- 与现有术语保持一致：**control points**、**release decisions**、**Evidence Pack**  
- 为事实性映射引用权威框架（OWASP、MITRE ATLAS、NIST）  
- 明确区分示例模式与已记录的真实事件（参见第 13 章）  

### 格式规范

- 章节内容仅使用 Markdown  
- 图表：编辑 `assets/diagrams/source/*.mmd`（以及章节中对应的 ` ```mermaid ` 代码块），并将 PNG 导出到 `assets/diagrams/`；章节中同时保留 Mermaid 与 `![](../assets/diagrams/…png)`，以确保在 Mermaid 渲染失败时 GitHub/Word 仍可正常显示  
- 使用表格呈现映射关系  
- 工具命令应归入[第 12 章附录](../../chapters-zh/12-threat-control-tools-map.md#附录参考性工具命令参考)——作为选读内容  
- 添加事实性控制措施或威胁陈述时，在主要小节末尾添加 **`### References / Source mapping`** ——参见[第 15 章可追溯性约定](../../chapters-zh/15-conclusion-appendix.md#可追溯性与来源映射规范)  

### 技术准确性

- 没有一手来源依据，不要添加未经验证的工具或 CVE 声明  
- 不要暗示 OWASP/OpenSSF/NIST 为本指南背书  
- 附录 E 中的模板属于**参考性（informative）**内容——添加示例时请予以说明  

## 评审流程

1. 维护者评审内容的准确性与一致性  
2. 内部引用链接检查  
3. 必须通过 CI 文档构建检查  
4. 与当前发布范围对齐后合并  

## 本仓库中的安全问题

参见 [SECURITY.md](SECURITY.md) —— 请勿针对凭据泄露或漏洞利用细节提交公开 Issue。

## 许可证

参与贡献即表示您同意您的贡献内容依据 [CC BY-SA 4.0](../../LICENSE) 许可证发布。

## 有疑问？

[发起 Discussion](https://github.com/MHaghighian/MLSecOps/discussions) 或提交 Issue。
