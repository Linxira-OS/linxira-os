# Linxira OS

> **Name notice:** Linxira OS is unrelated to LinxISA, linx-isa, or any custom
> instruction-set architecture project. It is an independent Linux distribution.
>
> **Brand notice:** Linxira™, Linxira OS™, Origin Frame™, Zeta™, and the Zeta LZ mark™ are unregistered trademarks and brand assets claimed through use by the Linxira OS project. Forks must rename and replace the marks. See the [Brand Asset Policy](https://linxira-os.github.io/en/docs/brand-assets/) and [TRADEMARKS.md](https://github.com/Linxira-OS/linxira-artwork/blob/master/TRADEMARKS.md).

**Linxira OS is a Linux workstation distribution for scientific and AI
workflows.**

> **New to Linux?** We strongly recommend starting with [Linux Mint](https://linuxmint.com/). Once you are comfortable with Linux, try an Arch-based distribution such as [CachyOS](https://cachyos.org/) before Linxira OS — we stay close to the native Arch Linux experience and expect some Linux experience. See the [Beginner's Guide](https://linxira-os.github.io/en/docs/newbie/).

> **Indefinitely deferred: Arch Linux ARM edition.** The previously planned Arch Linux ARM edition is indefinitely deferred; Linxira OS will revisit it only after NVIDIA ships its next-generation DGX and the project has sufficient budget. It is not released, has no fixed date, and is not a current product commitment. Linxira OS is not affiliated with or endorsed by the Arch Linux ARM project.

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

## Independence and Third-Party Trademarks

**Independence and third-party trademarks.** Linxira OS is an independent open-source project. It is not affiliated with, sponsored by, or endorsed by Arch Linux, Arch Linux ARM, the Arch Linux Project Lead, CachyOS, Linux Mint, KDE e.V., or any other upstream project. “Arch Linux” is used only descriptively to identify the upstream package baseline; Linxira OS does not distribute Arch Linux branding or claim official Arch Linux status. Linux is a registered trademark of Linus Torvalds; all other third-party names, marks, and logos belong to their respective owners. Recommendations of other distributions are independent opinions, not endorsements. Test images are provided as-is, without warranty; back up your data before installing.

---

## 简体中文

> **品牌声明：** Linxira™、Linxira OS™、Origin Frame（原点框）™、Zeta™ 与 Zeta LZ 标识™ 是 Linxira OS 项目通过使用主张的未注册商标与品牌资产。衍生发行版必须改名并更换标识。详见[品牌资产政策](https://linxira-os.github.io/zh/docs/brand-assets/)与 [TRADEMARKS.md](https://github.com/Linxira-OS/linxira-artwork/blob/master/TRADEMARKS.md)。

**Linxira OS 是一个面向科研与 AI 工作流的 Linux 工作站发行版。**

> **Linux 新手？** 我们强烈推荐先从 [Linux Mint](https://linuxmint.com/) 入门。熟悉一定 Linux 之后，建议先使用 [CachyOS](https://cachyos.org/) 等 Arch Linux 发行版，再来使用 Linxira OS——我们更接近原生 Arch Linux 的体验，需要一定的 Linux 经验。详见[新手向导](https://linxira-os.github.io/zh/docs/newbie/)。

> **无限期耽搁：Arch Linux ARM 版本。** 原计划的 Arch Linux ARM 版本无限期搁置；仅在 NVIDIA 发布下一代 DGX 且项目具备相应预算后再重新评估。目前尚未发布，没有固定日期，也不是当前产品承诺。Linxira OS 与 Arch Linux ARM 项目无隶属或背书关系。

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

## 独立性声明与第三方商标

**独立性声明与第三方商标。** Linxira OS 是一个独立的开源项目，与 Arch Linux、Arch Linux ARM、Arch Linux 项目负责人、CachyOS、Linux Mint、KDE e.V. 或任何上游项目均无隶属、赞助或背书关系。“Arch Linux”仅用于说明上游软件包基线，Linxira OS 不分发 Arch Linux 品牌标识，也不声称官方 Arch Linux 身份。Linux 是 Linus Torvalds 的注册商标；其他第三方名称、商标与标识归各自所有者。对其他发行版的推荐仅代表独立观点，不构成背书。测试镜像按“现状”提供，不附带担保；安装前请备份数据。
