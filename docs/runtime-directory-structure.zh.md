# 运行时目录图

> 按需读取的仓库布局参考。主 `CLAUDE.md` 只保留需要常驻上下文的 schema 与约束。

```text
wiki/
├── CLAUDE.md          ← runtime schema
├── index.md           ← 内容目录（YAML）
├── log.md             ← 时序日志（append-only）
├── papers/            ← 论文结构化摘要
├── concepts/          ← 技术概念综述
├── topics/            ← 研究方向地图
├── people/            ← 研究者追踪
├── claims/            ← 可验证的研究断言
├── outputs/           ← 生成结果页面
└── graph/             ← 自动生成（勿手动编辑）
    ├── edges.jsonl
    ├── context_brief.md
    └── open_questions.md

raw/
├── papers/            ← 用户自有 .tex / .pdf 来源
├── discovered/        ← /init 抓取的外部论文
├── tmp/               ← /init 生成的本地预处理来源（合成 / 翻译 sidecar）
├── notes/             ← 用户自有 .md 笔记
└── web/               ← 用户自有 HTML / Markdown

config/
├── .env.example
└── settings.local.json.example
```

## 快速提醒

- `raw/papers/`、`raw/notes/`、`raw/web/` 是用户自有输入。
- `raw/discovered/` 用于外部抓取论文，不是用户随手放文件的目录。
- `raw/tmp/` 是 `/init` 的生成型中间状态。
- `graph/` 是派生目录，只能通过 `tools/research_wiki.py` 维护。
