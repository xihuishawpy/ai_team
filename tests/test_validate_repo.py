import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_repo  # noqa: E402


def write(root: Path, relative_path: str, content: str) -> Path:
    path = root / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


class ValidateRepoTests(unittest.TestCase):
    def validate(self, files: dict[str, str]) -> list[str]:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            for path, content in files.items():
                write(root, path, content)
            return validate_repo.validate_repository(root)

    def test_rejects_business_knowledge_without_front_matter(self) -> None:
        errors = self.validate(
            {
                "40-biz-wiki/domain/model/order.md": "# Order model\n",
            }
        )

        self.assertTrue(
            any("formal knowledge card is missing YAML front matter" in error for error in errors),
            errors,
        )

    def test_exempts_business_glossary_and_example_documents(self) -> None:
        errors = self.validate(
            {
                "40-biz-wiki/glossary.md": "# Glossary\n",
                "40-biz-wiki/example-domain/model/demo.md": "---\ndocument_kind: example\n---\n# Demo\n",
            }
        )

        self.assertEqual([], errors)

    def test_rejects_empty_and_invalid_knowledge_metadata(self) -> None:
        errors = self.validate(
            {
                "30-tech-wiki/guidelines/bad.md": """---
id:
type: nonsense
status: draft
owner:
tags: []
applicable_phases: []
last_reviewed: 2026-99-99
sources: []
---

# Bad card
""",
            }
        )

        expected_fragments = [
            "empty required front matter value: id",
            "empty required front matter value: owner",
            "empty required front matter value: tags",
            "empty required front matter value: applicable_phases",
            "empty required front matter value: sources",
            "invalid type: nonsense",
            "invalid last_reviewed date: 2026-99-99",
        ]
        for fragment in expected_fragments:
            self.assertTrue(any(fragment in error for error in errors), f"{fragment} not in {errors}")

    def test_rejects_dangerous_and_local_link_schemes(self) -> None:
        errors = self.validate(
            {
                "README.md": (
                    "[js](javascript:alert(1))\n"
                    "[file](file:///etc/passwd)\n"
                    "[drive](C:/missing.md)\n"
                    "[unc](//server/share.md)\n"
                ),
            }
        )

        expected_fragments = [
            "disallowed link scheme: javascript:alert(1",
            "disallowed link scheme: file:///etc/passwd",
            "disallowed link scheme: C:/missing.md",
            "disallowed absolute or UNC link: //server/share.md",
        ]
        for fragment in expected_fragments:
            self.assertTrue(any(fragment in error for error in errors), f"{fragment} not in {errors}")

    def test_rejects_duplicate_knowledge_ids(self) -> None:
        card = """---
id: TK-TEST-001
type: guideline
status: draft
owner: Team
tags: [test]
applicable_phases: [review]
last_reviewed: 2026-07-14
sources:
  - ../../README.md
---

# Test card
"""
        errors = self.validate(
            {
                "30-tech-wiki/guidelines/a.md": card,
                "30-tech-wiki/guidelines/b.md": card,
                "README.md": "# Readme\n",
            }
        )

        self.assertTrue(any("duplicate id TK-TEST-001" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
