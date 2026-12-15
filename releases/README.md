# Release Manifests

Every promoted ISO has one immutable JSON manifest validated against
`manifest.schema.json`. A manifest binds the artifact to its exact source,
package cohort, build environment, and acceptance evidence.

Rejected diagnostics may be recorded, but their `acceptance` value must remain
`rejected-diagnostic`; they are not release candidates.

Required evidence includes source commits, Arch and Linxira package manifests,
repository database hashes, ISO SHA-256, ISO signature, SBOM path and hash, builder
identity, firmware boot results, disk-install results, both kernel/initramfs
results, first boot, Package Center transaction, and recovery acceptance.

## ISO signature evidence

Every distributed ISO ships a detached PGP signature `<iso>.sig` next to the ISO.
A `--sign --signing-key <fingerprint>` build signs each ISO it produced, then
writes `SHA256SUMS` over those images and emits `SHA256SUMS.sig` with the same
key; all of them are published together. Rules and verification commands
live in [`../docs/RELEASE_STANDARD.md`](../docs/RELEASE_STANDARD.md) §5 and
[ADR 0003](../docs/adr/0003-sign-release-isos.md). `linxira-iso-direct/scripts/verify-release.sh`
performs the detached-signature and fingerprint check; `sign-release.sh` only
signs and never stores key material.

The manifest schema has **no** signature field, and its `additionalProperties: false`
forbids adding one ad hoc. Until a schema revision adds it, record the following in
the promotion record / release announcement alongside the manifest:

| Field | Meaning |
|---|---|
| `isoSignature.path` | Path of the detached signature, e.g. `LinxiraOS-<version>-x86_64.iso.sig` |
| `isoSignature.sha256` | SHA-256 of the signature file |
| `sha256sums.path` / `sha256sums.sha256` | `SHA256SUMS` emitted by a `--sign` build |
| `sha256sumsSignature.path` / `.sha256` | `SHA256SUMS.sig` emitted by a `--sign` build |
| `signerFingerprint` | 40-hex primary fingerprint of the signing key |
| `signingSubkeyFingerprint` | 40-hex fingerprint of the signing subkey |
| `verifiedAt` / `verifiedBy` | UTC timestamp and person/tool that ran `gpg --verify` |

Verification must check the fingerprint, not only the exit status. The expected
values are primary `E1A4155F457D1481CA85EE6BF9D157739534BC29` and subkey
`D477286C296F1E1C35735E52B22DF3E636274191` (expires 2027-08-04). A good signature
from an unexpected key is not evidence.

Signature evidence alone does not promote a build: all seven acceptance gates and
a manifest are still required before anything may be called a release.
