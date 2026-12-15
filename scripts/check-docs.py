#!/usr/bin/env python3
"""校验 Linxira OS 文档：ADR 索引与 Markdown 相对链接。

- docs/adr/README.md 索引表的每一行链接目标必须存在。
- docs/adr/ 下除 README.md 与 template.md 外的每条记录必须在索引表中有链接。
- docs/ 与仓库根目录的 .md 中相对链接目标必须存在；
  http/https/mailto 与纯锚点链接忽略。
- 任何失败以退出码 1 结束。

仅使用 Python 标准库，Windows 与 Linux 行为一致。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
ADR_DIR = ROOT / "docs" / "adr"
ADR_INDEX = ADR_DIR / "README.md"
ADR_EXEMPT = {"README.md", "template.md"}

# 行内链接与图片：[text](target)、[text](<target> "title")、![alt](target)
LINK_RE = re.compile(
    r"!?\[[^\]]*\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\s*\)"
)
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def strip_code(text: str) -> str:
    """把围栏代码块与行内代码替换为空行/空串，保留行号。"""
    kept = []
    in_fence = False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            kept.append("")
            continue
        kept.append("" if in_fence else line)
    return re.sub(r"`[^`\n]*`", "", "\n".join(kept))


def iter_links(text: str):
    """产出 (行号, 原始目标)。"""
    for match in LINK_RE.finditer(text):
        target = match.group(1)
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        line = text.count("\n", 0, match.start()) + 1
        yield line, target


def is_external(target: str) -> bool:
    lowered = target.lower()
    if lowered.startswith(("#", "http://", "https://", "mailto:")):
        return True
    return bool(SCHEME_RE.match(target))


def resolve_target(base: Path, target: str) -> Path | None:
    """返回本地路径；外部链接返回 None。"""
    if is_external(target):
        return None
    path_part = target.split("#", 1)[0].split("?", 1)[0].strip()
    if not path_part:
        return None
    path_part = unquote(path_part)
    candidate = Path(path_part)
    if candidate.is_absolute():
        return ROOT / candidate.relative_to(candidate.anchor)
    return (base / candidate).resolve()


def check_adr_index() -> list[str]:
    errors: list[str] = []
    if not ADR_INDEX.is_file():
        return [f"缺少 ADR 索引: {ADR_INDEX.relative_to(ROOT)}"]

    indexed: set[Path] = set()
    lines = ADR_INDEX.read_text(encoding="utf-8").splitlines()
    in_index = False
    for line_no, line in enumerate(lines, start=1):
        if line.strip().startswith("## "):
            in_index = line.strip() == "## 索引"
            continue
        if not in_index:
            continue
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if not cells or all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if cells[0] == "编号":
            continue
        row_links = False
        for _, target in iter_links(stripped):
            resolved = resolve_target(ADR_DIR, target)
            if resolved is None:
                continue
            row_links = True
            indexed.add(resolved)
            if not resolved.exists():
                errors.append(
                    f"{ADR_INDEX.relative_to(ROOT)}:{line_no}: 索引链接目标不存在: {target}"
                )
        if not row_links:
            errors.append(
                f"{ADR_INDEX.relative_to(ROOT)}:{line_no}: 索引行没有本地文件链接"
            )

    for adr in sorted(ADR_DIR.glob("*.md")):
        if adr.name in ADR_EXEMPT:
            continue
        if adr.resolve() not in indexed:
            errors.append(
                f"{adr.relative_to(ROOT)}: ADR 未在 {ADR_INDEX.relative_to(ROOT)} 索引表中登记"
            )
    return errors


def markdown_files() -> list[Path]:
    files = sorted(ROOT.glob("*.md"))
    files.extend(sorted((ROOT / "docs").rglob("*.md")))
    return files


def check_relative_links() -> tuple[list[str], int, int]:
    errors: list[str] = []
    file_count = 0
    link_count = 0
    for path in markdown_files():
        file_count += 1
        text = strip_code(path.read_text(encoding="utf-8"))
        for line_no, target in iter_links(text):
            resolved = resolve_target(path.parent, target)
            if resolved is None:
                continue
            link_count += 1
            if not resolved.exists():
                errors.append(
                    f"{path.relative_to(ROOT)}:{line_no}: 相对链接目标不存在: {target}"
                )
    return errors, file_count, link_count


def main() -> int:
    errors = check_adr_index()
    link_errors, file_count, link_count = check_relative_links()
    errors.extend(link_errors)

    if errors:
        for error in errors:
            print(f"[check-docs] {error}", file=sys.stderr)
        print(f"[check-docs] 失败：{len(errors)} 个问题", file=sys.stderr)
        return 1

    print(
        f"[check-docs] 通过：ADR 索引与 {file_count} 个 Markdown 文件的 "
        f"{link_count} 个相对链接均有效"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
