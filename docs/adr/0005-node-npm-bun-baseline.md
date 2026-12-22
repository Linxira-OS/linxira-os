# 0005: 在标准目标基线与 WSL 预装 Node.js、npm 和 Bun

- **Status:** Accepted
- **Date:** 2026-12-22
- **Deciders:** 用户（所有者）
- **Links:** [`linxira-iso-direct/target-packages.x86_64`](https://github.com/Linxira-OS/linxira-iso-direct/blob/main/target-packages.x86_64)、[`linxira-wsl/wsl-packages.x86_64`](https://github.com/Linxira-OS/linxira-wsl/blob/main/wsl-packages.x86_64)、[`PHASE1_ARCHITECTURE.md`](../PHASE1_ARCHITECTURE.md)

## Context

Linxira OS 定位为 AI 原生系统。AI 编码代理、编辑器扩展与大量开发工具通过 npm
分发；上游 Zeta 产品的 npm 包也有明确的运行时要求：`@linxiraos/zeta` 的
`engines.bun` 要求 Bun >= 1.4.4，入口脚本使用 `#!/usr/bin/env bun`，而
`@linxiraos/ide` 的启动器要求 Node.js >= 18。

在本次改动前，`linxira-iso-direct/target-packages.x86_64` 与
`linxira-wsl/wsl-packages.x86_64` 都没有 `nodejs`、`npm` 或 `bun`；WSL 文档还要求
用户自行执行 `sudo pacman -S nodejs npm`，`linxira-config-hub` 也仅把两者列为
可选依赖。与此同时，桌面 ISO 必须保持完全离线可用，纯 Arch 最小安装是刻意保留的
上游纯净基线，Live ISO 是安装与恢复环境，三者不应被混为一谈。

## Decision

1. 将 `nodejs`、`npm` 与 `bun` 加入标准目标基线
   `linxira-iso-direct/target-packages.x86_64`。它们来自 Arch 官方仓库，并随
   pacman 解析进入 ISO 的离线仓库闭包；桌面版与完整无桌面安装都获得该运行时基线。
2. 将同样的 `nodejs`、`npm`、`bun` 加入 `linxira-wsl/wsl-packages.x86_64`，使 WSL
   开箱即可运行 npm 分发的 AI 工具与 Bun 原生工具。
3. Live ISO 与纯 Arch 最小安装（`target-packages-minimal.x86_64`）保持原来的包集合，
   不加入这组运行时。
4. 运行时本体由系统包管理（pacman）安装和更新；npm 生态中的第三方包仍是用户级、
   显式 opt-in 的工具，不在安装阶段联网执行 `npm install` 或 `bun install`。
5. 本决策只确定运行时基线。Zeta Code/IDE 是否改由 npm 取代 pacman 包、以及如何
   保持离线安装，仍属于后续独立决策。

## Consequences

- **收益：** 标准 Linxira 安装和 WSL 无需额外配置即可使用 `node`、`npm`、`bun`；
  AI 编码代理、常规 npm 工具、依赖 Bun 的 `@linxiraos/zeta` 和依赖 Node.js 的
  `@linxiraos/ide` 都有可用运行时；离线安装仍由 pacman 闭包保证。
- **代价：** 离线镜像闭包与 WSL 镜像增加运行时及其依赖体积（决策时 Arch 包压缩体积
  约为 `nodejs` 18.4 MB、`npm` 1.8 MB、`bun` 29.8 MB，尚未计依赖）；运行时版本
  跟随 Arch 滚动更新；文档与包清单需要保持同步。
- **触发条件：** 如果运行时体积明显破坏 ISO 大小目标，或上游 AI 工具迁移到其他
  运行时/分发方式，需要重新评估本基线。

## Alternatives

- **只装 Node.js/npm，不装 Bun：** 否决。`@linxiraos/zeta` 等 Bun 原生工具无法运行，
  与 AI 原生目标冲突。
- **只在桌面版预装：** 否决。AI 工具同样用于服务器/WSL；只放桌面会让 AI 原生定位
  依赖具体安装范围。
- **继续让用户手动安装：** 否决。所有者明确要求系统必须预装，AI 友好应开箱即用。
- **把运行时加入纯 Arch 最小基线：** 否决。该安装模式的产品定义是纯 Arch，不能被
  Linxira 额外运行时污染。
- **现在就用 npm 取代 Zeta 的 pacman 打包：** 本次不采用。桌面 ISO 必须离线安装，
  `@linxiraos/ide` 的 npm 版本也仍停在 1.5.20；需要单独的离线分发与发布线方案。

## Links

- [`PHASE1_ARCHITECTURE.md`](../PHASE1_ARCHITECTURE.md)（第 12 节，已按本 ADR 修订）
- [`linxira-iso-direct/target-packages.x86_64`](https://github.com/Linxira-OS/linxira-iso-direct/blob/main/target-packages.x86_64)
- [`linxira-wsl/wsl-packages.x86_64`](https://github.com/Linxira-OS/linxira-wsl/blob/main/wsl-packages.x86_64)
- [`@linxiraos/zeta`](https://www.npmjs.com/package/@linxiraos/zeta)、[`@linxiraos/ide`](https://www.npmjs.com/package/@linxiraos/ide)
