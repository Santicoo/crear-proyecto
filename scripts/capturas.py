"""Toma capturas de pantalla de rutas de una app web con Edge o Chrome headless.

Uso:
    python capturas.py --base-url http://localhost:5173 --out docs/capturas \
        "/=principal" "/productos=productos"

Cada ruta va como "ruta=nombre" y se guarda en <out>/<nombre>.png. No requiere
instalar nada: usa el Edge, Chrome o Chromium que ya esté en el sistema.
Requiere Python 3.10 o superior.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

BROWSER_CANDIDATES = [
    # Windows
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    # macOS
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]

BROWSER_COMMANDS = [
    "msedge", "microsoft-edge", "google-chrome", "google-chrome-stable",
    "chromium", "chromium-browser", "chrome",
]


def find_browser() -> str | None:
    for candidate in BROWSER_CANDIDATES:
        if Path(candidate).is_file():
            return candidate
    for command in BROWSER_COMMANDS:
        found = shutil.which(command)
        if found:
            return found
    return None


def undo_msys_conversion(route: str) -> str:
    """Git Bash convierte "/ruta" en "C:/Program Files/Git/ruta"; esto lo revierte."""
    if not re.match(r"^/?[A-Za-z]:[/\\]", route):
        return route
    git = shutil.which("git")
    if git:
        normalized = route.lstrip("/").replace("\\", "/")
        # git.exe puede estar en cmd/, bin/ o mingw64/bin/; la raíz es el
        # ancestro que contiene usr/bin (la raíz "/" de Git Bash).
        for ancestor in Path(git).resolve().parents:
            if (ancestor / "usr" / "bin").is_dir():
                git_root = ancestor.as_posix().rstrip("/") + "/"
                if normalized.lower().startswith(git_root.lower()):
                    return "/" + normalized[len(git_root):]
                break
    raise argparse.ArgumentTypeError(
        f"La ruta '{route}' parece convertida por Git Bash; ejecuta con MSYS_NO_PATHCONV=1"
    )


def parse_route(value: str) -> tuple[str, str]:
    if "=" not in value:
        raise argparse.ArgumentTypeError(f"Formato inválido '{value}', se espera ruta=nombre")
    route, name = value.split("=", 1)
    route = undo_msys_conversion(route)
    name = name.removesuffix(".png")
    if not route.startswith("/"):
        route = "/" + route
    return route, name


def http_status(url: str) -> int | None:
    """Devuelve el código HTTP de la URL, o None si no hay servidor respondiendo."""
    try:
        with urllib.request.urlopen(url, timeout=15) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base-url", required=True, help="URL base, por ejemplo http://localhost:3000")
    parser.add_argument("--out", default="docs/capturas", help="Carpeta de salida")
    parser.add_argument("--width", type=int, default=1440)
    parser.add_argument("--height", type=int, default=900)
    parser.add_argument("--wait", type=int, default=5000, help="Milisegundos para que cargue el JavaScript")
    parser.add_argument("--scale", type=float, default=1, help="Factor de escala del dispositivo (2 = alta densidad)")
    parser.add_argument("routes", nargs="+", type=parse_route, help='Pares "ruta=nombre"')
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    browser = find_browser()
    if not browser:
        print("No se encontró Edge ni Chrome. Usa Playwright (ver references/capturas.md).")
        return 2

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    base_url = args.base_url.rstrip("/")
    failures = 0

    # Un perfil propio evita que el navegador se una a una ventana que el usuario
    # tenga abierta, en cuyo caso termina sin generar la captura.
    with tempfile.TemporaryDirectory(prefix="capturas-") as profile_dir:
        for route, name in args.routes:
            target = out_dir / f"{name}.png"
            target.unlink(missing_ok=True)
            url = base_url + route

            status = http_status(url)
            if status is None:
                failures += 1
                print(f"FALLO  {url} (el servidor no responde; ¿está levantado?)")
                continue
            if status >= 400:
                failures += 1
                print(f"FALLO  {url} (HTTP {status}; no se captura una página de error)")
                continue

            command = [
                browser,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--no-first-run",
                "--no-default-browser-check",
                f"--user-data-dir={profile_dir}",
                f"--window-size={args.width},{args.height}",
                f"--force-device-scale-factor={args.scale}",
                f"--virtual-time-budget={args.wait}",
                f"--screenshot={target}",
                url,
            ]
            try:
                subprocess.run(command, capture_output=True, timeout=60 + args.wait // 1000)
            except subprocess.TimeoutExpired:
                pass
            if target.is_file() and target.stat().st_size > 0:
                print(f"OK     {url} -> {target}")
            else:
                failures += 1
                print(f"FALLO  {url} (no se generó {target.name})")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
