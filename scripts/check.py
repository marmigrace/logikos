"""Run every local check for this repository. CI runs the same command.

    python3 scripts/check.py

Dependency-free (Python 3.9+ and Git). Checks:
- local links and image paths in Markdown and HTML resolve to files in the repository
- SVG files are well-formed XML
- text files end with a newline (see .editorconfig)
- the checker's own unit tests pass

The Engineering Standards baseline itself runs in CI through the baseline Action
(.github/workflows/checks.yml).
"""

import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".py", ".svg", ".json", ".txt", ".toml"}
TEXT_NAMES = {".editorconfig", ".gitignore", "CODEOWNERS"}
MD_LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_REF = re.compile(r"\b(?:src|href)=\"([^\"]+)\"")
HTML_SRCSET = re.compile(r"\bsrcset=\"([^\"]+)\"")
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|#|//)", re.IGNORECASE)


def repo_files(root=ROOT):
    output = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    )
    names = {p.decode("utf-8") for p in output.split(b"\0") if p}
    return sorted(n for n in names if (root / n).is_file())


def local_targets(text):
    """Yield (line, target) for every local link or image reference in Markdown or HTML."""
    for number, line in enumerate(text.splitlines(), 1):
        refs = MD_LINK.findall(line) + HTML_REF.findall(line)
        for srcset in HTML_SRCSET.findall(line):
            refs += [part.strip().split()[0] for part in srcset.split(",") if part.strip()]
        for ref in refs:
            if not EXTERNAL.match(ref):
                yield number, ref


def check_links(root, files):
    problems = []
    for name in files:
        if not name.endswith(".md"):
            continue
        source = root / name
        for number, ref in local_targets(source.read_text(encoding="utf-8")):
            path = unquote(ref.split("#", 1)[0].split("?", 1)[0])
            target = (root / path.lstrip("/")) if path.startswith("/") else (source.parent / path)
            if not target.exists():
                problems.append(f"{name}:{number}: broken local link: {ref}")
    return problems


def check_svgs(root, files):
    problems = []
    for name in files:
        if name.endswith(".svg"):
            try:
                ET.parse(root / name)
            except ET.ParseError as error:
                problems.append(f"{name}: not well-formed XML: {error}")
    return problems


def check_final_newline(root, files):
    problems = []
    for name in files:
        path = root / name
        if path.suffix in TEXT_SUFFIXES or path.name in TEXT_NAMES:
            data = path.read_bytes()
            if data and not data.endswith(b"\n"):
                problems.append(f"{name}: no newline at end of file")
    return problems


CHECKS = (check_links, check_svgs, check_final_newline)


def main():
    files = repo_files()
    problems = [p for check in CHECKS for p in check(ROOT, files)]
    for problem in problems:
        print(problem)
    print(f"Checked {len(files)} files: {len(problems)} problem(s)")

    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"), top_level_dir=str(ROOT))
    tests_ok = unittest.TextTestRunner(verbosity=1).run(suite).wasSuccessful()
    return 0 if not problems and tests_ok else 1


if __name__ == "__main__":
    sys.exit(main())
