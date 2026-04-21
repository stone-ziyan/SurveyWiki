---
description: 为核心知识库工作流重置本地项目状态
argument-hint: "--scope wiki|raw|log|checkpoints|all"
---

# /reset

在需要干净重启时重置本地状态。

## Inputs

- 必填 `--scope`：`wiki`、`raw`、`log`、`checkpoints`、`all`

## Outputs

- dry-run 删除计划
- 在显式确认后执行删除或重置

## Wiki Interaction

### Reads
- `wiki/`
- `raw/`

### Writes
- 删除或重置 `wiki/`、`raw/` 与本地 checkpoints 下的文件

## Workflow

1. 先运行 `python3 tools/reset_wiki.py --scope <scope>` 查看计划。
2. 必须显式确认。
3. 只有确认后才运行 `python3 tools/reset_wiki.py --scope <scope> --yes`。
4. 如果没有重置 `log`，用 `tools/research_wiki.py log` 追加 reset 记录。

## Constraints

- 绝不能跳过确认。
- scope 包含 `raw/` 时必须明确提醒。
- 不触碰 `tools/`、`i18n/` 和 git 状态。

## Error Handling

- scope 非法时，列出合法取值并退出。
- 目录缺失时，安全报错，不继续删除。

## Dependencies

- `tools/reset_wiki.py`
- `tools/research_wiki.py`
