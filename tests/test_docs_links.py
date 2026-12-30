"""Maintained Markdown must not link to paths that do not exist."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

_SKIP_PARTS = {
    ".git",
    ".venv",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    ".benchmarks",
    "vendor",
    "output",
    "dist",
    "build",
}
_FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def _maintained_markdown() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if any(part in _SKIP_PARTS for part in relative.parts):
            continue
        files.append(path)
    return sorted(files)


def _relative_targets(text: str) -> list[str]:
    text = _FENCED_CODE_RE.sub("", text)
    text = _INLINE_CODE_RE.sub("", text)
    targets: list[str] = []
    for target in _LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "tel:", "#", "/")):
            continue
        resolved_target = target.split("#", 1)[0].split("?", 1)[0]
        if not resolved_target:
            continue
        # Figure references are rendered from the package root into the
        # git-ignored output/ tree, not committed beside the manuscript source.
        if resolved_target.startswith("output/"):
            continue
        targets.append(resolved_target)
    return targets


def test_relative_markdown_links_resolve() -> None:
    """Every maintained relative Markdown link resolves from its containing file."""
    broken: list[str] = []
    for path in _maintained_markdown():
        for target in _relative_targets(path.read_text(encoding="utf-8")):
            if not (path.parent / target).resolve().exists():
                broken.append(f"{path.relative_to(ROOT)}: {target}")
    assert broken == [], "broken relative Markdown links:\n" + "\n".join(broken)


def test_api_index_covers_modules_scripts_and_provider() -> None:
    """Keep the reference tied to real files and the public mission phases."""
    index = ROOT / "docs" / "api" / "index.md"
    reference = index.read_text(encoding="utf-8")
    links = {(index.parent / target).resolve() for target in _relative_targets(reference)}
    package = ROOT / "src" / "die_another_day"
    modules = {p for p in package.rglob("*.py") if p.name != "__init__.py"}
    scripts = {p for p in (ROOT / "scripts").glob("*.py") if p.name != "__init__.py"}
    assert modules and scripts
    assert (modules | scripts) <= links
    assert "MissionProvider" in reference
    for phase in ("brief", "recon", "plan", "execute", "debrief"):
        assert f"`{phase}(" in reference, phase
