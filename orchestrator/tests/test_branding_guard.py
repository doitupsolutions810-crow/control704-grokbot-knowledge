"""Guard the first-party source tree against retired product naming."""
from __future__ import annotations

from pathlib import Path


def test_retired_brand_absent_from_repository_text() -> None:
    root = Path(__file__).resolve().parents[2]
    retired = "g" + "r" + "o" + "k"
    extensions = {
        ".py", ".md", ".txt", ".json", ".yaml", ".yml", ".toml",
        ".sh", ".ps1", ".html", ".css", ".ini", ".conf", ".env",
    }
    excluded = {".git", ".venv", "venv", "__pycache__", "node_modules", ".pytest_cache"}
    offenders: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in extensions:
            continue
        if any(part in excluded for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if retired in text.casefold():
            offenders.append(str(path.relative_to(root)))
    assert not offenders, "Retired brand found in: " + ", ".join(sorted(offenders))
