# Editions and build strategy

Status: working document (2026-11-10). User-facing announcements:
[site](https://linxira-os.github.io/zh/blog/editions-and-build-strategy/) and
[wiki](https://linxira-os.github.io/linxira-wiki/editions/).

This document defines the edition boundaries. It is the governance reference
for repository placement, transaction backends, release cadence and support
claims. Code changes that cross an edition boundary require an update here.

## 1. Positioning

Linxira is a **removable layer on top of an upstream distribution**, not a
distribution built from scratch. The layer owns:

- catalog data and selection;
- transaction planning, confirmation, privileged apply and receipts;
- signed package repository and keyring;
- configuration entry points, update status, crash watch and welcome.

The base owns the kernel, hardware enablement and base userland.

## 2. Editions

| Edition | Base | Role | Cadence | Exit semantics | Status |
|---|---|---|---|---|---|
| Arch x86_64 | Arch Linux | Primary development machine; also inference | Rolling; monthly ISO snapshot (planned) | Remove `linxira-*`, return to vanilla Arch | Current mainline; the only committed product line |
| Ubuntu (possible direction) | A future Ubuntu LTS, evaluated only after Ubuntu ships a stable release with a 7.x kernel | Not committed; at most an internal apt-backend / exit-semantics proof of concept | No schedule; not necessarily in the coming years | Must stay removable if ever started | Uncommitted |
| Arch Linux ARM (indefinitely deferred) | Arch Linux ARM | ARM edition for special-chip devices (shelved) | No schedule | If ever started, must stay removable | Indefinitely deferred (revisit only after NVIDIA ships its next-generation DGX and the project has sufficient budget; see [ADR 0004](adr/0004-defer-arch-linux-arm-edition.md)) |

NixOS is **not** a product line. Zeta already provides Nix builds; use upstream
Nix in a container or VM. Do not maintain a NixOS configuration, flake or
distribution promise.

There is currently no Ubuntu image and no schedule for one. Ubuntu is a
possible direction, not a product promise; internal apt-backend or
exit-semantics prototypes do not constitute a product commitment. Only after
Ubuntu publishes a stable release whose kernel has entered 7.x will we evaluate
whether to build a long-term support edition on its LTS.

**Indefinitely deferred: Arch Linux ARM edition.** The previously planned ARM
edition based on [Arch Linux ARM](https://archlinuxarm.org/) for devices with
special chips is indefinitely deferred. Linxira OS will revisit it only after
NVIDIA ships its next-generation DGX and the project has sufficient budget. It
is not released, has no fixed date, and is not a current product commitment.
Linxira OS is not affiliated with or endorsed by the Arch Linux ARM project.
This is not an official Arch Linux ARM edition.

Non-goals:

- no Mint/Cinnamon base;
- no third desktop beyond KDE (primary) and an optional COSMIC spin;
- no home-grown kernel (v3 / CachyOS-derived) until a complete automation
  pipeline exists;
- no sponsor-bundled software or “agent count” marketing;
- no NixOS product line.

## 3. Release cadence

- **Arch**: monthly ISO snapshot of the rolling repository. The snapshot is a
  build artifact, not a new distribution release. Users keep rolling after
  install. Versioning: `YYYY.MM`.
- **Ubuntu**: not committed and not scheduled. Only after Ubuntu publishes a
  stable release whose kernel has entered 7.x will we evaluate whether to build
  a long-term support edition on its LTS. Ubuntu's own release cadence is
  external background only, not a Linxira plan.
- **NixOS**: not applicable.

## 4. Repository and contract boundaries

Shared repositories (base-agnostic policy / UI / content):

`linxira-catalog`, `linxira-components` (policy layer), `linxira-package-center`,
`linxira-component-manager`, `linxira-gaming-manager`,
`linxira-completion-agent`, `linxira-crash-watch`, `linxira-welcome`,
`linxira-recovery-diagnostics`, `linxira-config-hub` (adapters per edition),
`linxira-artwork`, `linxira-wiki`, `Linxira-OS.github.io`, `linxira-skills`.

Arch edition repositories:

`packages`, `linxira-iso-direct`, `linxira-hooks`, `linxira-update`,
`linxira-keys`, `linxira-packages`, `linxira-wsl`.

Ubuntu edition repositories (only if Ubuntu ever becomes a committed line;
currently no schedule):

- `linxira-ubuntu-packaging` — `debian/` packaging for all `linxira-*` sources;
- `linxira-ubuntu-iso` — Ubuntu Base + live/autoinstall profile (only if a full
  image is needed; internal proof-of-concept work may use a setup tool instead);
- apt backend for `linxira-components` (package inside the components repo or a
  dedicated adapter repo);
- vendor driver integration (Chinese GPU, DGX/N1X) as reviewed packages.

Contracts:

1. `linxira-catalog`: every application has a logical ID and a per-edition
   target map (`arch`, `ubuntu`); no package names in UI or installer.
2. `linxira-components`: `plan → confirm → apply → receipt` is shared; the
   execution backend is selected by edition:
   - Arch: fixed-argv `pacman`;
   - Ubuntu: fixed-argv `apt-get` / `dpkg-query`.
3. `linxira-update` / `linxira-config-hub`: source and update adapters per
   edition; one status schema for the UI.
4. ISO: separate build scripts per edition; shared selection/confirmation UX.

Do not use Git branches to separate editions. Use edition directories,
adapters and build profiles.

## 5. Supply chain and network

- Arch: AUR off by default; official repositories are signed; our packages are
  built and signed in CI.
- Ubuntu: unreviewed PPAs off by default; vendor debs are reviewed and
  republished in our signed repository; `curl | sh` is not recommended.
- China: Arch mirrors are the strongest; Ubuntu has Chinese archive and ISO
  mirrors; NixOS mirrors are not guaranteed, which is one reason it is not a
  product line. Our ISOs are hosted on GitCode / domestic object storage.
- DGX OS / NVIDIA downloads may be account- or network-gated; ARM support is an
  allowlist, not generic ARM.

## 6. Acceptance gates

- **Exit test**: remove all `linxira-*` packages; the base still boots, updates
  and reaches the network.
- **No hidden agents**: no agent starts without explicit user action; crash
  watch does zero-token triage and never uploads.
- **Catalog completeness**: every preinstalled or recommended application has a
  catalog entry with source, license, trust level and per-edition target.
- **Kernel ownership**: Arch uses the official kernel; if an Ubuntu line is ever
  committed, it uses HWE/vendor kernels; no custom kernel without automation.
