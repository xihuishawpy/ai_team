#!/usr/bin/env python3
"""Validate handbook links and lightweight knowledge structure."""

from __future__ import annotations

import re
import sys
from datetime import datetime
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
VALID_TYPES = {"model", "decision", "guideline", "pitfall", "process"}
ALLOWED_URI_SCHEMES = {"http", "https", "mailto"}
ID_PATTERN = re.compile(r"^(TK|BK)-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3}$")
WINDOWS_DRIVE_PATTERN = re.compile(r"^[A-Za-z]:[/\\]")
PLACEHOLDER_PATTERNS = (
    re.compile(r"\bYYYY-MM-DD\b"),
    re.compile(r"\bTK-TOPIC-001\b"),
    re.compile(r"\bteam-name\b"),
    re.compile(r"\b添加同一仓库内的相对链接\b"),
    re.compile(r"\b用一句话表达知识结论\b"),
)
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FRONT_MATTER_PATTERN = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


def repo_path(path: Path, root: Path = ROOT) -> str:
    return path.relative_to(root).as_posix()


def markdown_files(root: Path = ROOT) -> list[Path]:
    ignored_parts = {".git"}
    return [
        path
        for path in root.rglob("*.md")
        if not any(part in ignored_parts for part in path.relative_to(root).parts)
    ]


def parse_front_matter(text: str) -> dict[str, object] | None:
    match = FRONT_MATTER_PATTERN.match(text)
    if not match:
        return None

    data: dict[str, object] = {}
    current_key: str | None = None
    for raw_line in match.group(1).splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("- ") and current_key:
            value = data.setdefault(current_key, [])
            if not isinstance(value, list):
                value = []
                data[current_key] = value
            value.append(line[2:].strip())
            continue
        if ":" not in line:
            current_key = None
            continue
        key, value = line.split(":", 1)
        current_key = key.strip()
        data[current_key] = [] if value.strip() == "" else value.strip()
    return data


def is_formal_knowledge(path: Path, metadata: dict[str, object] | None, root: Path = ROOT) -> bool:
    relative = path.relative_to(root)
    if relative.name.lower() in {"readme.md", "catalog.md", "glossary.md"}:
        return False
    if metadata and metadata.get("document_kind") == "example":
        return False
    return any(relative == directory or directory in relative.parents for directory in FORMAL_KNOWLEDGE_DIRS)


def is_template_or_scaffold(path: Path, root: Path = ROOT) -> bool:
    relative = path.relative_to(root)
    return (
        relative.parts[0] in {"templates", "project-template", "contributions", "archive"}
        if relative.parts
        else False
    )


def validate_links(path: Path, text: str, root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for match in LINK_PATTERN.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith("#"):
            continue
        parsed = urlparse(target)
        if parsed.scheme:
            if parsed.scheme not in ALLOWED_URI_SCHEMES:
                errors.append(f"{repo_path(path, root)}: disallowed link scheme: {target}")
            continue
        if parsed.netloc or target.startswith(("//", "\\\\")):
            errors.append(f"{repo_path(path, root)}: disallowed absolute or UNC link: {target}")
            continue

        raw_path = unquote(parsed.path)
        if not raw_path:
            continue
        if WINDOWS_DRIVE_PATTERN.match(raw_path) or Path(raw_path).is_absolute():
            errors.append(f"{repo_path(path, root)}: disallowed absolute path link: {target}")
            continue

        resolved = (path.parent / raw_path).resolve()
        try:
            resolved.relative_to(root)
        except ValueError:
            errors.append(f"{repo_path(path, root)}: link escapes repository: {target}")
            continue

        if not resolved.exists():
            errors.append(f"{repo_path(path, root)}: broken relative link: {target}")
    return errors


def is_empty_value(value: object) -> bool:
    if value is None:
        return True
    if isinstance(value, list):
        return len([item for item in value if str(item).strip()]) == 0
    stripped = str(value).strip()
    return stripped == "" or stripped == "[]"


def metadata_text(metadata: dict[str, object], key: str) -> str:
    value = metadata.get(key, "")
    if isinstance(value, list):
        return ",".join(str(item).strip() for item in value)
    return str(value).strip()


def validate_knowledge_card(path: Path, text: str, seen_ids: dict[str, Path], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    metadata = parse_front_matter(text)
    if metadata is None:
        return [f"{repo_path(path, root)}: formal knowledge card is missing YAML front matter"]

    missing = sorted(REQUIRED_KNOWLEDGE_KEYS - metadata.keys())
    if missing:
        errors.append(
            f"{repo_path(path, root)}: missing required front matter keys: {', '.join(missing)}"
        )

    for key in sorted(REQUIRED_KNOWLEDGE_KEYS & metadata.keys()):
        if is_empty_value(metadata.get(key)):
            errors.append(f"{repo_path(path, root)}: empty required front matter value: {key}")

    status = metadata_text(metadata, "status")
    if status and status not in VALID_STATUSES:
        errors.append(f"{repo_path(path, root)}: invalid status: {status}")

    knowledge_type = metadata_text(metadata, "type")
    if knowledge_type and knowledge_type not in VALID_TYPES:
        errors.append(f"{repo_path(path, root)}: invalid type: {knowledge_type}")

    last_reviewed = metadata_text(metadata, "last_reviewed")
    if last_reviewed:
        try:
            datetime.strptime(last_reviewed, "%Y-%m-%d")
        except ValueError:
            errors.append(f"{repo_path(path, root)}: invalid last_reviewed date: {last_reviewed}")

    knowledge_id = metadata_text(metadata, "id")
    if knowledge_id and not ID_PATTERN.match(knowledge_id):
        errors.append(f"{repo_path(path, root)}: invalid id format: {knowledge_id}")
    if knowledge_id:
        previous = seen_ids.get(knowledge_id)
        if previous:
            errors.append(
                f"{repo_path(path, root)}: duplicate id {knowledge_id} also used by {repo_path(previous, root)}"
            )
        else:
            seen_ids[knowledge_id] = path

    relative = path.relative_to(root)
    if status == "archived" and "archive" not in relative.parts:
        errors.append(f"{repo_path(path, root)}: archived knowledge must live under archive/")
    if status in {"draft", "verified", "proven"} and "archive" in relative.parts:
        errors.append(f"{repo_path(path, root)}: active knowledge cannot live under archive/")

    return errors


def validate_placeholders(path: Path, text: str, root: Path = ROOT) -> list[str]:
    if is_template_or_scaffold(path, root):
        return []
    errors: list[str] = []
    for pattern in PLACEHOLDER_PATTERNS:
        if pattern.search(text):
            errors.append(f"{repo_path(path, root)}: template placeholder remains: {pattern.pattern}")
    return errors


def validate_repository(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    seen_ids: dict[str, Path] = {}

    for path in markdown_files(root):
        text = path.read_text(encoding="utf-8")
        metadata = parse_front_matter(text)
        errors.extend(validate_links(path, text, root))
        errors.extend(validate_placeholders(path, text, root))
        if is_formal_knowledge(path, metadata, root):
            errors.extend(validate_knowledge_card(path, text, seen_ids, root))
    return errors


def main() -> int:
    errors = validate_repository(ROOT)

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
