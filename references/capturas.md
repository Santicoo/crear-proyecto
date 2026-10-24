# Capturas para el README y la documentación

Se guardan en `docs/capturas/` con nombres en kebab-case que describan la pantalla
(`login.png`, `panel-principal.png`, `detalle-producto.png`). Prefiere datos de
ejemplo realistas (cargados con un seed) a pantallas vacías: una tabla con cinco
productos comunica mucho más que una tabla vacía.

## Según el tipo de proyecto

| Tipo | Cómo |
| --- | --- |
| Web (frontend o full stack) | Levantar el servidor de desarrollo y usar `scripts/capturas.py` |
| Web con login o pasos previos | Script de Playwright (abajo) |
| API | Capturar la UI de Swagger/OpenAPI (`/docs`, `/swagger`) con `scripts/capturas.py`; además, ejemplos reales de petición y respuesta en bloques de código |
| CLI | Bloques de código con la salida real de los comandos (copiada de una ejecución), no imágenes |
| Escritorio / móvil | Placeholder con comentario HTML y pedir la captura al usuario; si el entorno permite controlar el escritorio o un emulador y el usuario lo autoriza, se puede tomar |

## Apps web: scripts/capturas.py

Usa Edge o Chrome/Chromium en modo headless con un perfil temporal (no toca el
navegador ni las sesiones del usuario). No requiere instalar nada si alguno de los
dos está en el sistema.

1. Levanta el proyecto como proceso en segundo plano (en Claude Code, con
   `run_in_background`; en otros entornos, en una terminal aparte) y espera a que
   responda.
2. Ejecuta:
   ```bash
   python "<skill>/scripts/capturas.py" --base-url http://localhost:5173 --out docs/capturas "/=principal" "/productos=productos" "/reportes=reportes"
   ```
   Cada argumento es `ruta=nombre`. Opcionales: `--width 1440 --height 900`,
   `--wait 6000` (milisegundos para que cargue el JavaScript), `--scale 2` (imágenes
   nítidas para pantallas de alta densidad, pesan más).
3. Abre cada PNG con la herramienta de lectura de archivos y revisa que muestre la
   pantalla correcta, sin errores ni pantallas en blanco. El script ya descarta las
   rutas que responden con error HTTP, pero en una SPA (React, Vue, Angular) el
   servidor responde 200 a cualquier ruta, así que una página "no encontrada" solo
   se detecta mirando la imagen. Si alguna salió mal, aumenta `--wait` o usa
   Playwright.
4. Detén el servidor de desarrollo al terminar.

En Git Bash (Windows), las rutas que empiezan con `/` se convierten en rutas de
Windows; el script lo detecta y lo revierte. Si aun así falla, antepón
`MSYS_NO_PATHCONV=1` al comando.

## Pantallas detrás de login: Playwright

Si el proyecto ya usa Playwright o se necesita interactuar (iniciar sesión, abrir un
modal), escribe un script temporal fuera del proyecto con las credenciales de prueba
del seed del propio proyecto, nunca credenciales reales:

```js
import { chromium } from 'playwright';

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

await page.goto('http://localhost:5173/login');
await page.screenshot({ path: 'docs/capturas/login.png' });

await page.fill('#email', 'demo@ejemplo.com');
await page.fill('#password', 'demo1234');
await page.click('button[type=submit]');
await page.waitForURL('**/panel');
await page.screenshot({ path: 'docs/capturas/panel.png' });

await browser.close();
```

Requiere `npm i -D playwright` y `npx playwright install chromium`, que descarga un
navegador de unos 150 MB: pide permiso al usuario antes.

## Revisión visual

Si el entorno tiene un navegador que puedas controlar, úsalo para revisar cómo se ve
la interfaz y detectar problemas de diseño antes de capturar. Las capturas que van al
repositorio salen de `scripts/capturas.py` o de Playwright, porque son las que quedan
guardadas como archivo.
