# 0002: 废弃并归档 extendai-lab-cli、extendai-lab-Studio、linxira-pulse

- **Status:** Accepted
- **Date:** 2026-12-10
- **Deciders:** 用户（所有者）
- **Links:** [`governance/repositories.yaml`](../../governance/repositories.yaml)、[`linxira-wiki/docs/software/index.md`](https://github.com/Linxira-OS/linxira-wiki/blob/main/docs/software/index.md)、[0001](0001-registry-schema-owner-and-deleted.md)

## Context

`extendai-lab-cli`、`extendai-lab-Studio`、`linxira-pulse` 三个仓库此前由个人账号
`BOHUYESHAN-APB` 维护，并被所有者主动移出 `Linxira-OS` 组织。它们承载的 CLI、Studio、
AI 助手能力已经由 Zeta 承担，因此这三个仓库不再是产品线的一部分。

归位时它们被误迁回 `Linxira-OS` 组织，并在 registry 中登记为 `owner: Linxira-OS`、
`lifecycle: independent`。这与所有者“已移出组织”的决定相反，也会让读者误以为它们仍是
组织内独立维护的活跃项目。所有者随后纠正：仓库归属保持个人账号，登记改为 `deprecated`，
并在 GitHub 上归档。

## Decision

1. 三个仓库的 GitHub 归属保持 `BOHUYESHAN-APB`，不迁回 `Linxira-OS` 组织。
2. 三者在 GitHub 上归档（`archived=true`），维持原可见性：
   `extendai-lab-cli` 私有，`extendai-lab-Studio` 与 `linxira-pulse` 公开。
3. `governance/repositories.yaml` 中三条目改为 `owner: BOHUYESHAN-APB`、
   `lifecycle: deprecated`、`supersededBy: linxira-zeta`，`owns` 保留为历史归属。
4. 不重建、不迁回、不在本仓安排后续开发工作。

## Consequences

- 三者不再发布、不再维护；功能归属 Zeta，其开发由独立 agent 负责，不由本仓/本工作区承担。
- registry 与 wiki 保留其历史归属（`owns` + `owner`），读者可追溯能力去向，但不会把它们
  当作可用的活跃项目。
- 归档使仓库只读：仍可查阅历史代码与 issue，但无法再推送；若将来需要重新启用，必须显式
  取消归档并重开决策，不能靠改一行 `lifecycle` 悄悄复活。
- `supersededBy: linxira-zeta` 是唯一指向；没有并行承接方，也就不存在双重维护。

## Alternatives

- **迁回 `Linxira-OS` 组织继续维护**：与所有者“主动移出组织”的决定直接冲突，且三者的功能
  已由 Zeta 承担，只会产生重复维护面，否决。
- **删除仓库**：可让 GitHub 与 registry 更干净，但会丢失历史代码、issue 与归属证据，
  且删除不可逆；归档已足够表达“不再维护”，否决。
- **标记 `paused`**：`paused` 的语义是“临时暂停、取消归档即可继续”，会暗示随时恢复维护；
  本决策是能力被取代，不是暂停，否决。
- **保持 `independent` 不动**：登记与现实归属不符，误导读者，否决。

## Links

- 登记数据：[`governance/repositories.yaml`](../../governance/repositories.yaml)
- 生命周期说明：[`AGENTS.md`](../../AGENTS.md)
- 用户文档：`linxira-wiki` 的 `docs/software/index.md` 与 `docs/en/software/index.md`
- 相关决策：[0001 为仓库登记表增加 owner 与 deleted 生命周期](0001-registry-schema-owner-and-deleted.md)
