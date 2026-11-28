# DOCX 参考模板

Pandoc 仅将 `reference.docx` 用于 **Word 样式**（标题、正文、表格、题注）。

## 默认行为

`scripts/build-docx.py` 按以下顺序查找模板：

1. `--reference` CLI 参数
2. `MLSECOPS_REFERENCE_DOCX` 环境变量
3. `scripts/templates/reference.docx`（本目录）
4. 历史工作区文件（`MLSecOps-Guide-v0.1.pre-v0.1.2-backup.docx` 等）
5. 首次运行时从 [v1.0.0 GitHub Release DOCX](https://github.com/MHaghighian/MLSecOps/releases/download/v1.0.0/MLSecOps-Practical-Reference-Guide-v1.0.0.docx) **自动下载**

## 使用自定义模板

将已设置样式的 Word 文件复制到此处并命名为 `reference.docx`，或传入 `--reference path/to/file.docx`。

要从现有指南导出文件中创建一个仅包含样式的最小模板：

```bash
pandoc -o reference.docx --print-default-data-file reference.docx
# then paste styles from your guide into that file in Word, or use a prior release DOCX as-is
```

`reference.docx` 已加入 gitignore（大体积二进制文件）。请将规范的带样式导出文件保留在工作区中，或从 Releases 下载。
