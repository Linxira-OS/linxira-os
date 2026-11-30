# Linxira OS · 公开内容与推送规范

> 本文是博客、RSS、官网首页与系统内 Welcome 新闻页的**唯一内容分发规范**。
> 内容源在 `Linxira-OS.github.io`：`src/posts/`（新文章）与 `src/data/blog.ts`
> （2026-09 之前的历史文章）。发布口径另见 `docs/RELEASE_STANDARD.md`。

## 1. 唯一内容源

- 文章只写在官网仓；其他仓不复制正文。
- 官网构建时生成：
  - `/rss.xml` —— 简体中文 RSS，包含**全部**文章。
  - `/en/rss.xml` —— 英文 RSS，包含**全部**文章。
  - `/news.json` —— Welcome 新闻页数据，只包含**推送**文章。
- 组织 README 的版本/日期/体积徽章读官网 `src/data/releases.json`，不写死数字。

## 2. 分类与 frontmatter

每篇文章必须有：

```yaml
---
title: "…"
date: 2026-11-30
tag: announcement   # announcement | technical
lang: zh            # zh | en
desc: "…"
welcome: true       # 可选；不写时按 tag 推导
---
```

默认推送规则：

| `tag` | 默认 `welcome` | 去向 |
|---|---|---|
| `announcement` | `true` | 官网 + RSS + Welcome 新闻 |
| `technical` | `false` | 官网 + RSS，仅网站阅读 |
| 任意 | 显式 `welcome: true` | 例外推送到 Welcome |
| 任意 | 显式 `welcome: false` | 例外只留在网站/RSS |

“更新内容/发布说明”统一用 `tag: announcement`；技术长文、基准报告、设计取舍
默认 `tag: technical`，只有确实需要系统内提示时才显式 `welcome: true`。
简体与英文文章必须成对；缺一侧时 `allPosts` 回退到现有语言，但发布前应补齐。

## 3. 语言策略

- **只有简体中文（`zh_CN`）推送中文标题/链接。**
- 其他所有语言（`zh_TW`、`de`、`es`、`fr`、`ja`、`ko`、`pt_BR`、`ru` 等）默认推送英文。
- RSS 两套：`/rss.xml`（zh-CN）与 `/en/rss.xml`（English）；其他语言订阅英文源。
- `/news.json` 同时带 `title`（中文）与 `title_en`（英文）；Welcome 按上述规则选择。

## 4. 发布稿要求

- 测试镜像必须写明“测试镜像，不是正式版”；不得写“正式版/released”。
- 版本公告至少包含：版本号、日期、文件大小、SHA-256 或校验页链接、已知限制。
- 不粘贴原始 JSON、完整事务计划、日志全文、密钥、令牌、个人信息。
- 技术文章可以带代码/配置，但不得包含未公开的凭据或内部主机名。
- 引用外部事实给链接；竞品/上游名称写准确。

## 5. 迁移与例外

- 既有文章按 `tag` 自动分类，无需逐篇改 frontmatter；例外才加 `welcome`。
- 新增文章默认走 `tag` 规则；改推送范围只改 frontmatter，不改 Welcome 代码。
- `news.json` 只取最近 12 条 `welcome: true`；更早的留在 RSS/官网。
- 任何“只在网站有”的内容不要加 `welcome: true`。

## 6. 校验

官网构建后检查：

```sh
test -s dist/rss.xml
test -s dist/en/rss.xml
node -e 'const p=require("./dist/news.json"); if(!Array.isArray(p)||p.some(x=>!x.title_en)) process.exit(1)'
```

Welcome 侧：`news.json` 取不到时显示离线回退链接；`zh_CN` 用中文，其余语言用英文。
