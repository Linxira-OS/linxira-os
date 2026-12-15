# Linxira OS

> **Name notice:** Linxira OS is unrelated to LinxISA, linx-isa, or any custom
> instruction-set architecture project. It is an independent Linux distribution.
>
> **Brand notice:** Linxira™, Linxira OS™, Origin Frame™, Zeta™, and the Zeta LZ mark™ are unregistered trademarks and brand assets claimed through use by the Linxira OS project. Forks must rename and replace the marks. See the [Brand Asset Policy](https://linxira-os.github.io/en/docs/brand-assets/) and [TRADEMARKS.md](https://github.com/Linxira-OS/linxira-artwork/blob/master/TRADEMARKS.md).

**Linxira OS is a Linux workstation distribution for scientific and AI
workflows.**

The baseline uses packages and tooling from the official Arch Linux repositories.
Live media, the installed target, and first-online completion are separate
delivery scopes. Phase 1 ships exactly two desktops — Plasma and COSMIC — plus a
headless install (full toolset, or a minimal baseline sized like plain Arch).
Offline installation guarantees the complete Plasma and COSMIC closures. No
additional desktop editions are planned.

The target uses Btrfs, Timeshift, `linux`, and `linux-lts`. Desktops, system
capabilities, scientific capabilities, and applications have separate data
semantics. Category and preset nodes never become indivisible installation
units. Welcome provides status and routing; Package Center, Config CLI, driver,
kernel, update, and recovery products keep independent ownership boundaries.

RC17 was rejected after a real disk installation exposed an initramfs failure,
and remains frozen as a rejected diagnostic. The diagnosed fix passed clean
Calamares packaging and disposable Btrfs dual-kernel target tests. The current
test image is 2026.12.05, still a test build; no official release has been
announced yet.

## Product Architecture

- [Phase 1 Architecture](docs/PHASE1_ARCHITECTURE.md) - current authority
- [Architecture](docs/ARCHITECTURE.md)
- [Milestone 1](docs/MILESTONE_1.md)
- [Installer UX](docs/INSTALLER_UX.md)
- [Linxira Welcome](docs/LINXIRA_WELCOME.md)
- [Software Catalog](docs/SOFTWARE_CATALOG.md)
- [Repository Strategy](docs/REPOSITORY_STRATEGY.md)
- [Roadmap](docs/ROADMAP.md)

Documents that describe RC7-RC13 are retained as historical evidence. When they
conflict with the Phase 1 architecture, the Phase 1 document is authoritative.

## Governance

- [Repository ownership](governance/repositories.yaml)
- [Repository policy](governance/REPOSITORY_POLICY.md)
- [Release manifests](releases/README.md)
- [Publication and push policy](governance/PUBLICATION_POLICY.md)

## Related Repositories

### Distribution

- [linxira-artwork](https://github.com/Linxira-OS/linxira-artwork)
- [linxira-wiki](https://github.com/Linxira-OS/linxira-wiki)
- [Linxira-OS.github.io](https://github.com/Linxira-OS/Linxira-OS.github.io)
- [linxira-iso-direct](https://github.com/Linxira-OS/linxira-iso-direct)
- [packages](https://github.com/Linxira-OS/packages)

### System Software

- [linxira-welcome](https://github.com/Linxira-OS/linxira-welcome)
- [linxira-package-center](https://github.com/Linxira-OS/linxira-package-center)
- [linxira-config-hub](https://github.com/Linxira-OS/linxira-config-hub)
- [linxira-components](https://github.com/Linxira-OS/linxira-components)
- [linxira-catalog](https://github.com/Linxira-OS/linxira-catalog)
- [linxira-hooks](https://github.com/Linxira-OS/linxira-hooks)

### Bioinformatics

- [linxira-bio-sdk](https://github.com/Linxira-OS/linxira-bio-sdk) — Local-first bioinformatics analysis platform with 50+ analysis capabilities
  - [Website](https://linxira-os.github.io/bio-sdk/) · [Wiki](https://github.com/Linxira-OS/linxira-bio-sdk/wiki)

### Independent AI Projects

- [extendai-lab-Studio](https://github.com/BOHUYESHAN-APB/extendai-lab-Studio) — archived; superseded by Zeta
- [extendai-lab-cli](https://github.com/BOHUYESHAN-APB/extendai-lab-cli) — archived; superseded by Zeta
- [linxira-pulse](https://github.com/BOHUYESHAN-APB/linxira-pulse) — archived; superseded by Zeta
- [linxira-skills](https://github.com/Linxira-OS/linxira-skills)

## Relationship Notice

Linxira OS is built directly on Arch Linux and is an independent project not
affiliated with or endorsed by Arch Linux. Linxira OS is not affiliated with or
endorsed by CachyOS.

---

## 简体中文

> **品牌声明：** Linxira™、Linxira OS™、Origin Frame（原点框）™、Zeta™ 与 Zeta LZ 标识™ 是 Linxira OS 项目通过使用主张的未注册商标与品牌资产。衍生发行版必须改名并更换标识。详见[品牌资产政策](https://linxira-os.github.io/zh/docs/brand-assets/)与 [TRADEMARKS.md](https://github.com/Linxira-OS/linxira-artwork/blob/master/TRADEMARKS.md)。

**Linxira OS 是一个面向科研与 AI 工作流的 Linux 工作站发行版。**

当前基线直接使用 Arch Linux 官方仓库的软件包与工具链。Live ISO、正式目标系统和
首次联网完成是三个独立交付范围。第一阶段只提供两个桌面 —— Plasma 与 COSMIC ——
以及无桌面安装（完整工具集，或与 Arch 基线等量的超精简版）；离线 ISO 保证
Plasma 与 COSMIC 的完整安装闭包。不计划增加其他桌面版本。

目标系统使用 Btrfs、Timeshift、`linux` 与 `linux-lts`。桌面、系统能力、科学能力和
应用拥有不同数据语义；应用与能力按树形叶子独立选择，分类和 preset 不是不可拆分
安装单位。Welcome 只负责状态和路由，Package Center、Config CLI、驱动、内核、
更新和恢复工具分别维护自己的产品边界。

RC17 因真实写盘安装中的 `crc32c-intel` initramfs 故障被拒绝，并冻结为 rejected
diagnostic。故障修复已通过 clean-built Calamares 包和 disposable Btrfs 双内核 target
验证；当前测试镜像为 2026.12.05，仍为测试版，未发布正式版。

## Release readiness

发布前检查与整改清单见 [发布前检查与整改清单](docs/PRE_RELEASE_AUDIT_2026-10.md)。
