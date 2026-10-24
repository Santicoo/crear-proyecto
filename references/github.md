# Publicación en GitHub

Publicar es visible para otros (y si es público, indexable), así que se confirma
justo antes del push aunque el cuestionario ya haya dicho "sí".

## 1. Verificar herramientas

```bash
git --version
gh --version
gh auth status
```

- **Sin git** o **sin gh**: ofrece instalarlos con el gestor de paquetes del
  sistema y pide permiso antes, porque es una instalación. Si el usuario prefiere no
  instalar gh, usa la alternativa manual del paso 5.

  | Sistema | git | gh |
  | --- | --- | --- |
  | Windows | `winget install --id Git.Git -e` | `winget install --id GitHub.cli -e` |
  | macOS | `xcode-select --install` o `brew install git` | `brew install gh` |
  | Linux | gestor de la distribución (`apt`, `dnf`, `pacman`) | instrucciones oficiales en https://github.com/cli/cli#installation |

  En Windows, después de instalar hay que abrir una terminal nueva para que el
  comando quede disponible; mientras tanto se puede llamar con su ruta completa
  (`C:\Program Files\GitHub CLI\gh.exe`).
- **gh sin sesión**: el inicio de sesión lo hace el usuario, nunca tú. Pídele que
  ejecute `gh auth login` en su terminal y que te avise. No pidas ni manejes tokens
  ni contraseñas.

## 2. Preparar el repositorio local

1. Revisa que `.gitignore` cubra dependencias, builds, `.env`, archivos del IDE y del
   sistema (`node_modules/`, `dist/`, `__pycache__/`, `.venv/`, `.env`, `.vscode/`,
   `.idea/`, `Thumbs.db`, `.DS_Store`).
2. Busca secretos antes del primer commit: claves en el código, `.env` reales,
   archivos `*.pem` o `credentials*.json`. Si aparecen, muévelos a variables de
   entorno.
3. Busca archivos grandes (más de 50 MB): GitHub rechaza los de más de 100 MB.
4. Agrega `LICENSE` con el texto oficial de la licencia elegida, con el año actual y
   el nombre del autor. Si se eligió "sin licencia", no crees el archivo: sin él, el
   código queda con todos los derechos reservados.
5. `git init -b main` si aún no hay repositorio.

### Si el proyecto ya tiene git

- Respeta su historial: nada de `git init` de nuevo, `rebase` ni `push --force`.
- Revisa `git status`: si hay cambios sin commitear del usuario, pregúntale si se
  incluyen en el commit de documentación o van aparte.
- Revisa `git remote -v`: si ya tiene `origin`, no crees otro repositorio; pregunta
  si se sube a ese remoto o a uno nuevo. Si ya tiene remoto, la visibilidad ya está
  decidida en GitHub; consúltala con `gh repo view --json visibility` y solo
  cámbiala (`gh repo edit --visibility ...`) si el usuario lo pide.
- Si `.env` u otros secretos ya están en el historial, avisa: agregarlos al
  `.gitignore` ahora no los borra de los commits anteriores, así que esas claves
  deben considerarse expuestas y cambiarse.

## 3. Commits

- Mensajes en español, formato Conventional Commits, sin emojis y en modo
  imperativo, describiendo el cambio y no el proceso:
  `feat: agregar gestión de productos`, `docs: agregar README y arquitectura`,
  `chore: configurar linter y formateador`. Nada de mensajes vagos como `cambios`,
  `fix` o `wip`.
- Un commit por hito del plan (Fase 5 de SKILL.md) y uno final de documentación:
  cuentan la historia del proyecto mejor que un único commit gigante.
- Usa la identidad de git configurada por el usuario (`git config user.name`); si no
  hay ninguna, pídele que la configure en lugar de inventarla.

## 4. Confirmar y publicar con gh

Muestra al usuario, y espera su "sí":

```
Repositorio:  <usuario>/<nombre>
Visibilidad:  privado | público
Descripción:  <una línea>
Archivos:     <número> (lista de carpetas principales)
```

Luego:

```bash
gh repo create <nombre> --private --source . --remote origin --push --description "<descripción>"
```

(`--public` si eligió público.) Si el nombre ya existe en su cuenta, avisa y pregunta
otro nombre; no sobrescribas un repositorio existente.

Después, agrega temas para que el repositorio sea encontrable:

```bash
gh repo edit --add-topic react,nodejs,postgresql
```

## 5. Alternativa sin gh

1. Pide al usuario que cree un repositorio vacío en https://github.com/new con el
   nombre y la visibilidad acordados, **sin** README, licencia ni `.gitignore` (para
   evitar conflictos con el primer push), y que te pase la URL.
2. Con su URL:
   ```bash
   git remote add origin https://github.com/<usuario>/<nombre>.git
   git push -u origin main
   ```
   Si git pide credenciales, las ingresa el usuario en la ventana o terminal que
   abra su gestor de credenciales; nunca las escribas tú.

## 6. Comprobar el resultado

- Abre la URL del repositorio (con un navegador que puedas controlar, si el entorno
  tiene uno, o pídele al usuario que la abra) y revisa que el README
  se renderice: imágenes visibles, diagramas Mermaid dibujados, tabla de contenidos
  funcionando.
- Entrega el enlace al usuario.
