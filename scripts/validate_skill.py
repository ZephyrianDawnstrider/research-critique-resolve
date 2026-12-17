"""Check the canonical instruction-only skill's structure (not model behavior)."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "research-critique-resolve" / "SKILL.md"


def validate(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"Cannot read {path}: {exc}"]

    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", text, re.DOTALL)
    if match is None:
        return ["Expected YAML frontmatter followed by Markdown instructions."]

    # This repository intentionally uses only two single-line frontmatter fields.
    # This is a repository-specific check, not a general-purpose YAML parser.
    fields = {}
    errors = []
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if not separator or key not in {"name", "description"} or key in fields:
            errors.append(f"Unexpected or duplicate frontmatter field: {key!r}")
            continue
        fields[key] = value.strip()

    name = fields.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("Name must be lowercase hyphenated ASCII, 1–64 characters.")
    if name != path.parent.name:
        errors.append("Name must match the enclosing skill directory.")

    description = fields.get("description", "")
    if not description or len(description) > 1024 or "<" in description or ">" in description:
        errors.append("Description must contain 1–1024 characters and no angle brackets.")

    if not match.group(2).strip():
        errors.append("Skill instructions must not be empty.")
    return errors


def main() -> int:
    errors = validate(SKILL)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print("PASS: canonical skill structure is valid (model behavior not tested).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
