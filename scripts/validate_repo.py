#!/usr/bin/env python3
"""Validate handbook links and lightweight knowledge structure."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
FORMAL_KNOWLEDGE_DIRS = (
    Path("30-tech-wiki"),
    Path("40-biz-wiki"),
)
REQUIRED_KNOWLEDGE_KEYS = {
    "id",
    "type",
    "status",
    "owner",
    "tags",
    "applicable_phases",
    "last_reviewed",
    "sources",
}
VALID_STATUSES = {"draft", "verified", "proven", "archived"}
PLACEHOLDER_PATTERNS = (
    re.compile(r"\bYYYY-MM-DD\b"),
    re.compile(r"\bTK-TOPIC-001\b"),
    re.compile(r"\bteam-name\b"),
    re.compile(r"\b添加同一仓库内的相对链接\b"),
    re.compile(r"\b用一句话表达知识结论\b"),
)
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FRONT_MATTER_PATTERN = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


def repo_path(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def markdown_files() -> list[Path]:
    ignored_parts = {".git"}
    return [
        path
        for path in ROOT.rglob("*.md")
        if not any(part in ignored_parts for part in path.relative_to(ROOT).parts)
    ]


def parse_front_matter(text: str) -> dict[str, str] | None:
    match = FRONT_MATTER_PATTERN.match(text)
    if not match:
        return None

    data: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("- ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def is_formal_knowledge(path: Path, metadata: dict[str, str] | None) -> bool:
    relative = path.relative_to(ROOT)
    if relative.name.lower() in {"readme.md", "catalog.md"}:
        return False
    if metadata and metadata.get("document_kind") == "example":
        return False
    if metadata and metadata.get("id", "").startswith(("TK-", "BK-")):
        return True
    return Path("30-tech-wiki") in relative.parents


def is_template_or_scaffold(path: Path) -> bool:
    relative = path.relative_to(ROOT)
    return (
        relative.parts[0] in {"templates", "project-template", "contributions", "archive"}
        if relative.parts
        else False
    )


def validate_links(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    for match in LINK_PATTERN.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith("#"):
            continue
        parsed = urlparse(target)
        if parsed.scheme or target.startswith("mailto:"):
            continue

        raw_path = unquote(parsed.path)
        if not raw_path:
            continue

        resolved = (path.parent / raw_path).resolve()
        try:
            resolved.relative_to(ROOT)
        except ValueError:
            errors.append(f"{repo_path(path)}: link escapes repository: {target}")
            continue

        if not resolved.exists():
            errors.append(f"{repo_path(path)}: broken relative link: {target}")
    return errors


def validate_knowledge_card(path: Path, text: str, seen_ids: dict[str, Path]) -> list[str]:
    errors: list[str] = []
    metadata = parse_front_matter(text)
    if metadata is None:
        return [f"{repo_path(path)}: formal knowledge card is missing YAML front matter"]

    missing = sorted(REQUIRED_KNOWLEDGE_KEYS - metadata.keys())
    if missing:
        errors.append(
            f"{repo_path(path)}: missing required front matter keys: {', '.join(missing)}"
        )

    status = metadata.get("status", "")
    if status and status not in VALID_STATUSES:
        errors.append(f"{repo_path(path)}: invalid status: {status}")

    knowledge_id = metadata.get("id", "")
    if knowledge_id:
        previous = seen_ids.get(knowledge_id)
        if previous:
            errors.append(
                f"{repo_path(path)}: duplicate id {knowledge_id} also used by {repo_path(previous)}"
            )
        else:
            seen_ids[knowledge_id] = path

    relative = path.relative_to(ROOT)
    if status == "archived" and "archive" not in relative.parts:
        errors.append(f"{repo_path(path)}: archived knowledge must live under archive/")
    if status in {"draft", "verified", "proven"} and "archive" in relative.parts:
        errors.append(f"{repo_path(path)}: active knowledge cannot live under archive/")

    return errors


def validate_placeholders(path: Path, text: str) -> list[str]:
    if is_template_or_scaffold(path):
        return []
    errors: list[str] = []
    for pattern in PLACEHOLDER_PATTERNS:
        if pattern.search(text):
            errors.append(f"{repo_path(path)}: template placeholder remains: {pattern.pattern}")
    return errors


def main() -> int:
    errors: list[str] = []
    seen_ids: dict[str, Path] = {}

    for path in markdown_files():
        text = path.read_text(encoding="utf-8")
        metadata = parse_front_matter(text)
        errors.extend(validate_links(path, text))
        errors.extend(validate_placeholders(path, text))
        if is_formal_knowledge(path, metadata):
            errors.extend(validate_knowledge_card(path, text, seen_ids))

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
