# Linxira OS · 发布与测试规范 (Release Standard)

> 本文件是**发布/测试的唯一权威规范**。工作区总纲见工作区根 `AGENTS.md`。
> release manifest 的字段规格见 [`releases/README.md`](../releases/README.md) 与
> [`releases/manifest.schema.json`](../releases/manifest.schema.json);
> 验收项清单见 [`docs/ROADMAP.md`](ROADMAP.md)。

## 1. 两种产物口径(勿混)

- **测试版 (test build)**:迄今所有构建的镜像(含 2026.12.05 / r17 / 2026-09-30)都属此类。
  可对外下载,但**不称正式版**、不宣称"已发布 (released)"。
- **正式版 (release)**:须通过第 3 节全部验收门,并有 release manifest 记录在案。
  **目前尚无正式版。**

文案与 README 必须用 "test build / 测试镜像 / 可下载测试镜像" 的措辞,
不得用 "正式版 / 官方发布 / released"。

## 2. 全自动发布链

```
源仓改 VERSION → release.yml 建 v-tag Release → packages/auto-bump.yml 扫描建 PR
→ 自动 squash 合并 → packages.yml 构建 + 签名 → 同步到 Linxira-OS/linxira-packages
```

- **排除**:calamares / shelly(外部上游)、`linxira-zeta`(独立,稳定前进链)。
- `packages.yml` 的 `pull_request` 事件**跳过 publish 是安全设计**(PR 代码不自动发布);
  真正发布靠 squash 合并后的 **push 事件**。日志里 "publish skipping" 指 PR run,不是故障。
- 全链**零人工**;不要手工改 `linxira-packages` 或手工 bump PKGBUILD 绕开链。

## 3. 正式版验收门(全部通过方可称 release)

1. 固件引导:BIOS + UEFI
2. 写盘安装:BIOS + UEFI
3. 双内核(`linux` / `linux-lts`)引导 + initramfs
4. 首次启动
5. Package Center 事务
6. 恢复路径(含 Timeshift 快照创建/还原、live-ISO 恢复)
7. 发布物签名与完整性:ISO 的 detached PGP 签名(`.iso.sig`)可验签且签名者指纹相符;
   包签名与已安装文件完整性校验通过

对应 `docs/ROADMAP.md` 的 `Verification` 与 `Release` 段;未全部勾选前,不得称 release。

以上全部可在 QEMU 内完成(SeaBIOS / OVMF、装到虚拟盘),不依赖真机或特定显卡;显卡驱动只由
驱动管理链路负责生成安装步骤,不是发布门。

## 4. Release manifest(发布档案)

- 每张**正式发布**镜像配一份不可变 JSON,按 `releases/manifest.schema.json` 校验。
- 必须绑定的证据:源码提交、Arch/Linxira 包清单、`[linxira]` repo 数据库哈希、
  ISO SHA-256、SBOM、构建者身份、各验收门结果。
- **许可证据(2026-10-24 起强制)**:镜像内 `/usr/share/doc/linxira/` 必须含
  `THIRD-PARTY-NOTICES.md`、`SOURCE-OFFER`、`license-manifest.json` 三件套,
  由 `packages/scripts/generate-notices.py` 在构建期从 pacman 数据库生成;
  manifest 的 `notices` / `sourceOffer` / `licenseManifest` 三个 artifact 字段
  绑定其路径与 SHA-256。任何 Linxira 包缺 `/usr/share/licenses/<包名>/` 即为构建缺陷。
- **签名证据**:manifest schema 目前没有签名字段,不得向其塞未声明字段
  (`additionalProperties: false`)。`.iso.sig`、`SHA256SUMS` 与 `SHA256SUMS.sig`
  的路径、哈希与签名者指纹记录在发布说明与
  [`releases/README.md`](../releases/README.md) 的证据表中。
- `acceptance: rejected-diagnostic` 的记录可保留,但不作为 release candidate。
- **从下一次构建起**,构建过程随构建一并产出这些证据;已被拒绝或已丢失的历史构建
  **不回溯补建**。

## 5. 签名与密钥

- 签名密钥金库在工作区根 `.keys/` —— **禁止提交、禁止外传**。
- 包文件与仓库库文件(`.db` / `.files`)必须签名;keyring 随 `[linxira]` 仓库分发。
- **ISO detached 签名(2026-12-10 起强制)**:每个对外分发的镜像(测试版与正式版)
  都必须在同一目录发布 `<iso>.sig`,签名对象是 ISO 本体。构建脚本以
  `--sign --signing-key <指纹>` 启用(`--sign` 缺少 `--signing-key` 直接报 usage),
  可用 `--gnupg-home <DIR>` 指定密钥环。签名成功后对本次构建产出的每个 `.iso`
  生成 `<iso>.sig`,并同时产出 `SHA256SUMS` 与 `SHA256SUMS.sig`;
  ISO、`SHA256SUMS` 与两个签名文件一并发布。任一签名或验签失败,整个构建失败。
- 验签与指纹核对(缺一不可):
  ```
  ./linxira-iso-direct/scripts/verify-release.sh --key <主钥指纹> \
    --input <iso> --signature <iso>.sig
  ./linxira-iso-direct/scripts/verify-release.sh --key <主钥指纹> \
    --input SHA256SUMS --signature SHA256SUMS.sig
  sha256sum -c SHA256SUMS
  ```
  等价的直接 gpg 操作:
  ```
  gpg --verify <iso>.sig <iso>
  gpg --verify SHA256SUMS.sig SHA256SUMS
  sha256sum -c SHA256SUMS
  gpg --fingerprint <signer>
  ```
  发布说明必须给出验签公钥的指纹,并与 [ADR 0003](adr/0003-sign-release-isos.md) 一致:
  主钥 `E1A4 155F 457D 1481 CA85 EE6B F9D1 5773 9534 BC29`,
  签名子钥 `D477 286C 296F 1E1C 3573 5E52 B22D F3E6 3627 4191`(2027-08-04 到期)。
  指纹不符、密钥已过期,或 `gpg` 报 `BAD` / `ERRSIG` / `EXPKEYSIG`,一律视为验签失败,
  该镜像不得发布,门 7 不通过。
- 私钥只由构建者的 keyring / 金库提供(例如 `GNUPGHOME`),**不入仓、不进 CI 产物**;
  签名脚本不得要求把口令写进脚本、环境文件或日志。
- ISO 签名只证明来源与完整性,不改变产物口径:未通过第 3 节全部 7 门并具备 manifest 的镜像
  仍是测试版。

## 6. 回滚

- 目标系统为 Btrfs + Timeshift 快照;正式发布须同时公布**已知限制与回滚程序**。

## 7. 发布禁令

- 未过验收门不得称 release,不得把 README / 官网改成"正式版"。
- 不得在无 manifest 证据的情况下勾选 ROADMAP 发布项。
- 不得把测试镜像的构建期产物(包清单、db、SBOM)当作正式发布证据使用。