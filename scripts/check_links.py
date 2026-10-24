"""Revisa enlaces e imágenes relativos en los archivos Markdown de un proyecto.

Uso:
    python check_links.py <carpeta-o-archivo.md> [...]

Comprueba que cada destino relativo exista y que las anclas (#seccion) apunten a
un encabezado real, generando los identificadores igual que GitHub. Ignora
enlaces externos (http, mailto...). Sale con código 1 si hay enlaces rotos.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

IGNORED_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".nuxt", "out", "coverage",
    "venv", ".venv", "env", "__pycache__", "target", "bin", "obj", ".idea",
    ".vscode", ".gradle", "Pods", ".dart_tool",
}

EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:", "//", "ftp://")

FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")
MD_LINK = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+[\"'][^\"']*[\"'])?\s*\)")
REF_DEFINITION = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s+[\"'(].*)?$")
HTML_ATTR = re.compile(r"""\b(?:src|href)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
HTML_ANCHOR = re.compile(r"""<a\s[^>]*\b(?:id|name)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")


def github_slug(text: str) -> str:
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def iter_lines_outside_code(text: str):
    in_fence = False
    for line_no, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield line_no, line


def collect_anchors(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if path in cache:
        return cache[path]
    anchors: set[str] = set()
    seen: dict[str, int] = {}
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        cache[path] = anchors
        return anchors
    for _, line in iter_lines_outside_code(text):
        anchors.update(match.lower() for match in HTML_ANCHOR.findall(line))
        heading = HEADING.match(line)
        if not heading:
            continue
        slug = github_slug(heading.group(2))
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    cache[path] = anchors
    return anchors


def iter_targets(text: str):
    for line_no, line in iter_lines_outside_code(text):
        visible = INLINE_CODE.sub("", line)
        for pattern in (MD_LINK, HTML_ATTR):
            for target in pattern.findall(visible):
                yield line_no, target
        definition = REF_DEFINITION.match(visible)
        if definition:
            yield line_no, definition.group(1)


def check_file(md_file: Path, anchor_cache: dict[Path, set[str]]):
    try:
        text = md_file.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return
    for line_no, target in iter_targets(text):
        if target.lower().startswith(EXTERNAL_PREFIXES):
            continue
        path_part, _, anchor = target.partition("#")
        path_part = unquote(path_part.split("?", 1)[0])
        destination = (md_file.parent / path_part).resolve() if path_part else md_file.resolve()

        if not destination.exists():
            yield line_no, target, "no existe el archivo"
            continue
        if anchor and destination.suffix.lower() in {".md", ".mdx"}:
            if unquote(anchor).lower() not in collect_anchors(destination, anchor_cache):
                yield line_no, target, "no existe el encabezado"


def iter_markdown(root: Path):
    if root.is_file():
        yield root
        return
    for path in root.rglob("*"):
        if any(part in IGNORED_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path.suffix.lower() in {".md", ".mdx"}:
            yield path


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 2 or sys.argv[1] in {"-h", "--help"}:
        print(__doc__)
        return 0 if len(sys.argv) > 1 else 2

    anchor_cache: dict[Path, set[str]] = {}
    broken = 0
    for arg in sys.argv[1:]:
        root = Path(arg)
        if not root.exists():
            print(f"No existe: {root}")
            return 2
        for md_file in iter_markdown(root):
            for line_no, target, reason in check_file(md_file, anchor_cache):
                broken += 1
                print(f"{md_file}:{line_no}  {target}  ({reason})")

    if broken:
        print(f"\n{broken} enlace(s) roto(s).")
        return 1
    print("Todos los enlaces relativos funcionan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
