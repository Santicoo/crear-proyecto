"""Busca emojis y símbolos decorativos en los archivos de texto de un proyecto.

Uso:
    python check_emojis.py <carpeta-o-archivo> [...]
    git log --format=%B | python check_emojis.py -

Con "-" revisa la entrada estándar (útil para mensajes de commit). Sale con
código 1 si encuentra alguno e imprime archivo:línea:columna, el carácter y su
código Unicode. Ignora dependencias, builds, lockfiles y binarios.
"""

import sys
import unicodedata
from pathlib import Path

IGNORED_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".nuxt", "out", "coverage",
    "venv", ".venv", "env", "__pycache__", ".pytest_cache", ".mypy_cache",
    "target", "bin", "obj", ".idea", ".vscode", ".gradle", "Pods", ".dart_tool",
}

TEXT_EXTENSIONS = {
    ".md", ".mdx", ".txt", ".rst", ".html", ".htm", ".css", ".scss", ".sass",
    ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro",
    ".py", ".java", ".kt", ".kts", ".swift", ".dart", ".go", ".rs", ".rb", ".php",
    ".cs", ".cpp", ".c", ".h", ".hpp", ".sql", ".json", ".yml", ".yaml", ".toml",
    ".xml", ".ini", ".env", ".example", ".sh", ".ps1", ".bat", ".gradle",
}

TEXT_FILENAMES = {"Dockerfile", "Makefile", "LICENSE", ".gitignore", "COMMIT_EDITMSG"}

IGNORED_FILES = {
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "bun.lockb", "poetry.lock",
    "Pipfile.lock", "composer.lock", "Cargo.lock", "Gemfile.lock", "pubspec.lock",
}

# Rangos de emojis y pictogramas. No incluye flechas simples ni caracteres de
# dibujo de cajas, que son útiles en árboles de carpetas.
EMOJI_RANGES = [
    (0x1F000, 0x1FAFF),  # emojis, pictogramas, banderas, símbolos suplementarios
    (0x2600, 0x27BF),    # símbolos misceláneos y dingbats (check, estrellas, etc.)
    (0x2B00, 0x2BFF),    # flechas y figuras decorativas
    (0x2300, 0x23FF),    # relojes, reproductores y similares
    (0x1F1E6, 0x1F1FF),  # indicadores regionales (banderas)
    (0xFE0F, 0xFE0F),    # selector de variación de emoji
    (0x200D, 0x200D),    # unión de ancho cero (secuencias de emojis)
    (0x20E3, 0x20E3),    # tecla encerrada
]

# Caracteres de esos rangos que sí son tipográficos y no decorativos.
ALLOWED = {
    0x2318,  # tecla Command
    0x2325,  # tecla Option
    0x232B,  # borrar
    0x23CE,  # retorno
}


def is_emoji(char: str) -> bool:
    code = ord(char)
    if code in ALLOWED:
        return False
    return any(start <= code <= end for start, end in EMOJI_RANGES)


def is_text_file(path: Path) -> bool:
    if path.name in IGNORED_FILES:
        return False
    return path.suffix.lower() in TEXT_EXTENSIONS or path.name in TEXT_FILENAMES


def iter_files(root: Path):
    if root.is_file():
        yield root
        return
    for path in root.rglob("*"):
        if any(part in IGNORED_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file() and is_text_file(path):
            yield path


def scan(path: Path):
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return
    yield from scan_text(text)


def scan_text(text: str):
    for line_no, line in enumerate(text.splitlines(), start=1):
        for col, char in enumerate(line, start=1):
            if is_emoji(char):
                name = unicodedata.name(char, "SIN NOMBRE")
                yield line_no, col, char, f"U+{ord(char):04X} {name}"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 2 or sys.argv[1] in {"-h", "--help"}:
        print(__doc__)
        return 0 if len(sys.argv) > 1 else 2

    found = 0
    for arg in sys.argv[1:]:
        if arg == "-":
            stdin = sys.stdin.buffer.read().decode("utf-8", errors="replace")
            for line_no, col, char, info in scan_text(stdin):
                found += 1
                print(f"<stdin>:{line_no}:{col}  {char}  {info}")
            continue
        root = Path(arg)
        if not root.exists():
            print(f"No existe: {root}")
            return 2
        for file in iter_files(root):
            for line_no, col, char, info in scan(file):
                found += 1
                print(f"{file}:{line_no}:{col}  {char}  {info}")

    if found:
        print(f"\n{found} emoji(s) o símbolo(s) decorativo(s) encontrados.")
        return 1
    print("Sin emojis.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
