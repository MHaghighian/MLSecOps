# 图表资源（PNG）

指南中使用的静态图表导出文件（GitHub、Word、PDF、MkDocs）。

| 章节文件 | PNG 文件 | Mermaid 源文件 |
|---|---|---|
| `01-intro.md` | `01-intro_01.png`、`01-intro_02.png` | `source/01-intro_01.mmd`，… |
| `06-pipeline.md` | `06-pipeline_01.png`、`06-pipeline_02.png` | `source/06-pipeline_01.mmd`，… |
| `07-llm-rag-security.md` | `07-llm-rag-security_01.png` … `_03.png` | `source/07-llm-rag-security_*.mmd` |
| `08-agentic-ai-security.md` | `08-agentic-ai-security_01.png` … `_06.png` | `source/08-agentic-ai-security_*.mmd` |
| `09-anti-patterns.md` | `09-anti-patterns_01.png` | `source/09-anti-patterns_01.mmd` |
| `10-monitoring-soc-ir.md` | `10-monitoring-soc-ir_01.png`、`_02.png` | `source/10-monitoring-soc-ir_*.mmd` |
| `11-governance-evidence.md` | `11-governance-evidence_01.png`、`_02.png` | `source/11-governance-evidence_*.mmd` |
| `12-threat-control-tools-map.md` | `12-threat-control-tools-map_01.png` | `source/12-threat-control-tools-map_01.mmd` |
| `16-kubernetes-deployment-reference.md` | `16-kubernetes-deployment-reference_01.png` | `source/16-kubernetes-deployment-reference_01.mmd` |
| `17-appendix-e-implementation-reference.md` | `17-appendix-e-implementation-reference_01.png` … `_21.png`、`_e17.png`（标注处另含手工绘制的 `_07`–`_21.svg`） | `source/17-appendix-e-implementation-reference_*.mmd`（含 `_07`–`_21.svg`） |

**示例 A 图表（`_07`–`_12`）：** 手工绘制的 SVG（设计源文件）+ PNG（嵌入章节中）。`_07`–`_09` 的 Mermaid `.mmd` 仅作回退保留；`_10`–`_12` 采用 SVG 优先（循环/记忆、基础设施、分层）。

**示例 B 图表（`_13`–`_15`）：** SVG 优先（未加固、已加固、摄取+对话流程）。

**示例 C 图表（`_16`–`_18`）：** SVG 优先（未加固推理服务、已加固准入+隔离、准入/服务流程）。

**示例 D 图表（`_19`–`_21`）：** SVG 优先（未加固网站、已加固拆分运行时、对话/入队流程）。

```bash
python scripts/gen_example_a_svgs.py
python scripts/gen_example_a_flow_mitigation_svgs.py
python scripts/gen_example_b_svgs.py
python scripts/gen_example_c_svgs.py --png
python scripts/gen_example_d_svgs.py --png
# then rasterize source/*.svg → assets/diagrams/*.png (e.g. @resvg/resvg-js)
```

**重新生成其他 PNG：** 编辑 `source/*.mmd`，然后从仓库根目录运行：

```bash
python scripts/build-docx.py --render-mermaid
```

**发布说明：** 章节中同时包含 ` ```mermaid ` 代码块（来自这些源文件）及紧随其后的 PNG。MkDocs Pages 通过 `extra_javascript` 渲染 Mermaid；GitHub/Word 保留 PNG 作为回退方案。

**保留 PNG 的原因：** GitHub 的 Mermaid 渲染器在面对较长的 `flowchart LR` 链条和特殊字符时经常失败，先显示加载旋转图标，随后报错 *Unable to render rich display*。
