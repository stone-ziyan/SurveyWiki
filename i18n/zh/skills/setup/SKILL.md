---
description: 检查 SurveyWiki 核心版的本地配置状态
---

# /setup

查看当前本地配置状态，仅服务于核心知识库工作流。

## Inputs

- 读取 `.env`（若存在）
- 读取 `.claude/.current-lang`（若存在）
- 只读取本地配置文件

## Outputs

- 当前配置状态摘要
- 核心工作流下一步建议

## Wiki Interaction

### Reads
- None

### Writes
- None

## Workflow

1. 检查 `.env` 是否存在，以及可选环境变量是否已配置。
2. 检查 `.claude/settings.local.json` 是否存在。
3. 若 `.claude/.current-lang` 存在，则确认当前语言。
4. 输出状态，不修改文件。

## Constraints

- 不改写 `.env`。
- 不依赖已移除的 review、实验类服务。
- 指导只围绕 `/init -> /ingest -> /ask -> /check`。

## Error Handling

- 若 `.env` 不存在，提示使用 `setup.sh` 或 `setup.ps1`。
- 若 `.claude/` 不存在，提示 Claude Code 运行时文件尚未初始化。

## Dependencies

- `.env`
- `.claude/settings.local.json`
- `setup.sh`
- `setup.ps1`
