# 0001: 为仓库登记表增加 owner 与 deleted 生命周期

- **Status:** Accepted
- **Date:** 2026-12-10
- **Deciders:** 用户（所有者）
- **Links:** [`governance/repositories.yaml`](../../governance/repositories.yaml)、[`AGENTS.md`](../../AGENTS.md)

## Context

`governance/repositories.yaml` 是仓库归属与生命周期的唯一权威。2026-12 核对时发现两类登记与现实不符：

- **10 条 404**：8 个 `paused` 配置仓（`linxira-fish-config`、`linxira-zsh-config`、
  `linxira-gnome-settings`、`linxira-kde-settings`、`linxira-hypr-noctalia`、
  `linxira-niri-noctalia`、`linxira-settings`、`linxira-wallpapers`）在 GitHub 上已不存在；
  `linxira-hello`、`linxira-iso` 两个 `deprecated` 条目同样为 404。把已消失的仓库继续标成
  `paused`，会让读者误以为它们只是暂停写入、随时可恢复。
- **6 个未登记仓**：GitHub org 中真实存在但 registry 没有条目——`Linxira-OS/.github`、
  `TSP-sdk`、`linxira-bio-sdk`、`linxira-knowledge-base`、`linxira-plymouth-theme`、
  `linxira-zeta`。其中 `linxira-plymouth-theme` 是 ISO 构建硬依赖（`build-direct-iso.sh`
  缺少 `linxira.plymouth` 会直接 `exit 2`），漏登记会掩盖构建输入。
- **归属与 org 不一致**：`extendai-lab-cli`、`extendai-lab-Studio`、`linxira-pulse` 等条目
  实际位于个人账号，仅凭仓库名无法判断由谁维护。
- **消费者约束**：`linxira-wiki/scripts/generate-manifest.py` 只读取 `lifecycle` / `owns` /
  `upstream`，未知字段被忽略；因此扩展 schema 不得改变这些字段的既有语义。
- “仓库删除/归档先改 registry 留理由，再做引用检索与文档清理，最后动 GitHub/本地”的既有流程
  缺少一个能表达“已删除”的终态。

## Decision

在 `repositories.yaml` 的仓库条目上：

1. 增加单值字段 `owner`：GitHub 账号名（org 或用户），不带 `@`。仅在归属可经 GitHub 验证时写入；
   404 或无法验证的条目不写、不猜测。
2. 增加生命周期终态 `lifecycle: deleted`：表示该仓库已不存在且不重建。删除条目保留在
   `repositories.yaml` 中并保留原有 `owns`（历史归属语义）；理由与核实日期写在文件末尾注释区，
   不新增日期/理由字段。
3. `deprecated` 语义不变：仍表示被取代但条目保留，继续用 `supersededBy` 指向替代者。
   `linxira-hello`、`linxira-iso` 虽为 404，仍按 `deprecated` 记录。
4. 8 个 404 配置仓改为 `lifecycle: deleted`；补登 `linxira-plymouth-theme`（active，构建期输入，
   非包）、`linxira-bio-sdk`、`linxira-knowledge-base`、`linxira-zeta`、`TSP-sdk`（均 independent）；
   `Linxira-OS/.github` 因现有 schema 无法表达“组织配置仓无 owns 语义”，只写注释、不登记。
5. 本决策只调整登记模型。GitHub 仓库删除/归档与本地目录清理是独立动作，本次不执行、不回溯
   重建任何已消失的仓库。

## Consequences

- **收益**：404 与“暂停”不再混淆；读者能区分“被取代”“已删除”“仍在维护”；构建硬依赖与
  实际 owner 有据可查。
- **消费者影响**：wiki manifest 生成器继续按 `lifecycle` / `owns` / `upstream` 解析，新增
  `owner` 与 `deleted` 值不会破坏生成；但下游凡按 `lifecycle` 分支的逻辑必须把 `deleted`
  当终态处理，不能当作 `paused` 的别名。
- **维护代价**：`deleted` 条目永久保留，registry 会随历史增长；理由只存在于文件末尾注释，
  结构化查询拿不到删除时间。新增 `owner` 需要按 GitHub 实际归属逐条核实，不能批量填 org。
- **流程影响**：`AGENTS.md` 的生命周期说明、清理流程与 wiki 文档必须与 registry 同步；
  删除仓库仍须先改 registry、再做引用检索，最后动 GitHub/本地。
- **触发复审**：schema 需要机器可读的删除日期/理由、需要表达“组织配置仓”这类无 `owns` 条目，
  或 GitHub 归属再次变化时，重新评估本决策。

## Alternatives

- **继续用 `paused` 伪装 404**：不改 schema、改动最小；但 `paused` 的原意是“仓库存在、仅防误触”，
  与“已消失”冲突，消费者和读者都会误判，否决。
- **直接删掉条目**：registry 更短；但丢失历史归属、删除原因与“不要重建”的结论，日后再遇到同名仓
  会重复调查，否决。
- **重建 8 个配置仓**：可让 404 消失；但这些内容已并入 ISO skel/artwork，重建只会产生需要持续
  维护的空壳仓与额外 CI 面，用户已明确不重建，否决。

## Links

- 登记数据：[`governance/repositories.yaml`](../../governance/repositories.yaml)
- 生命周期与文档纪律：[`AGENTS.md`](../../AGENTS.md)
- 发布口径：[`docs/RELEASE_STANDARD.md`](../RELEASE_STANDARD.md)
- 生成物约束：`linxira-wiki/scripts/generate-manifest.py`（只读取 `lifecycle` / `owns` / `upstream`）
