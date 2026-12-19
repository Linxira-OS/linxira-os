# 0004: 将 Arch Linux ARM 版本标记为无限期耽搁

- **Status:** Accepted
- **Date:** 2026-12-19
- **Deciders:** 用户（所有者）
- **Links:** [`docs/ROADMAP.md`](../ROADMAP.md)、[`docs/EDITIONS.md`](../EDITIONS.md)、[`README.md`](../../README.md)、[`linxira-wiki/docs/editions.md`](https://github.com/Linxira-OS/linxira-wiki/blob/master/docs/editions.md)

## Context

Arch Linux ARM 版本此前列在路线图的「发布后再考虑 / 计划中」，定位为面向特殊芯片设备的
可选版本，没有固定日期，计划在 x86 主线稳定后评估推进。

已完成的可行性核验：

- 21 个非 Zeta 包已有 aarch64 构建/发布配置；其中 4 个架构相关包在原生 ARM CI 构建通过，
  aarch64 仓库索引与依赖解析校验通过。Zeta 三个二进制包仍只有 x86_64 资产。
- `linxira-iso-direct` 仍只支持 x86_64：包清单、离线仓库和启动链均硬编码 x86_64，
  没有 aarch64 镜像/profile 或启动方案。
- ARM 显卡驱动取决于目标板与 ALARM 内核/固件：树莓派可走 VideoCore 开源栈；
  NVIDIA 在 ARM64 虽有 open kernel modules 包，但属平台相关路径，必须在真实硬件上验证，
  WSL/QEMU 无法验证。
- 所有者决定：当前不再推进 ARM 版本；只有 NVIDIA 发布下一代 DGX 且项目具备相应预算后
  再重新评估。

## Decision

1. 在路线图、editions、README、wiki 与官网统一将 Arch Linux ARM 版本标记为
   **无限期耽搁**（indefinitely deferred）。
2. 不为该版本安排时间表，不创建 aarch64 镜像/profile 或进行硬件适配，也不将其作为当前
   产品承诺对外宣传。
3. 仅在 NVIDIA 发布下一代 DGX 且项目具备相应预算后重新评估；恢复推进需要新的所有者决策
   与 ADR。
4. 已完成的 aarch64 包构建与发布链不回滚；是否停用另行决策。

## Consequences

- **收益**：路线图与对外口径不再暗示 ARM 版本会按计划推进；避免围绕尚未确定的
  特殊芯片/GPU 目标继续投入镜像与真机适配。
- **代价**：近期不会提供面向树莓派或特殊芯片设备的 Linxira ARM 版本；现有 aarch64
  包仓库继续运行，但没有对应的发行版镜像。
- **触发条件**：NVIDIA 发布下一代 DGX 且项目有预算时重新评估；是否停用现有 aarch64
  CI/仓库由后续独立决策处理。

## Alternatives

- **继续保持「计划中」**：与所有者「无限期耽搁」的决定冲突，也会让读者误以为近期会有
  ARM 版本，否决。
- **立即删除全部 aarch64 包构建与仓库**：会丢弃已经验证通过的构建/发布链，删除比保留
  更难恢复；本次不扩大范围，否决。
- **先购买树莓派/ARM 机器再决定**：所有者明确暂不投入，且目标平台尚未明确，否决。

## Links

- 路线图：[`docs/ROADMAP.md`](../ROADMAP.md)
- 版本与构建策略：[`docs/EDITIONS.md`](../EDITIONS.md)
- 架构范围：[`docs/ARCHITECTURE.md`](../ARCHITECTURE.md)
- 用户文档：[`linxira-wiki/docs/editions.md`](https://github.com/Linxira-OS/linxira-wiki/blob/master/docs/editions.md)
