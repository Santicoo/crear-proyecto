---
name: crear-proyecto
description: >-
  Crea, documenta y entrega proyectos de software (web, APIs, móvil, escritorio, CLI).
  Antes de escribir código hace un cuestionario (stack, GitHub, nombre del repositorio,
  visibilidad, licencia), propone arquitecturas con una recomendada y presenta un plan
  para aprobar; luego construye con código profesional, genera documentación técnica
  en español y un README con capturas reales y sin emojis, y lo publica en GitHub si se
  pide. También prepara proyectos ya hechos para entregarlos sin reestructurar su
  código y actualiza la documentación cuando el proyecto avanza. Úsala siempre que el
  usuario pida crear, hacer, montar, entregar, subir a GitHub o dejar listo un
  proyecto, trabajo, app, sistema, página web, API o programa, nuevo o existente,
  aunque no mencione arquitectura ni documentación, o cuando escriba /crear-proyecto.
argument-hint: "[descripción del proyecto o ruta al enunciado]"
---

# crear-proyecto

Flujo para pasar de un pedido ("hazme un sistema de inventario en React") a un
proyecto entregable: planeado, construido, documentado y, si se quiere, publicado
en GitHub.

Argumentos: `$ARGUMENTS`

## Principios

- **No adivines decisiones que le corresponden al usuario.** Un proyecto hecho
  rápido sobre supuestos equivocados (otro framework, otro nombre de repositorio,
  público cuando debía ser privado) cuesta más que dos minutos de preguntas.
- **Planea antes de escribir código.** Un error en el modelo de datos o en un
  contrato de API descubierto a mitad de camino obliga a rehacer capas enteras;
  descubrirlo en el plan cuesta una línea.
- **Código de nivel profesional.** Claro, consistente y sin ruido: pocos
  comentarios y solo los que explican el porqué. El detalle está en
  `references/estandares-codigo.md`.
- **Cero emojis** en todo lo que produzca la skill: README, documentación,
  comentarios, commits, textos de interfaz y salidas de consola. Tampoco símbolos
  que cumplen el mismo papel (checks, estrellas, cohetes, banderas). En entregas
  académicas y laborales se leen como poco serios; la jerarquía visual se logra con
  encabezados, tablas, badges, diagramas y capturas.
- **Documentación en español**, salvo que el usuario pida explícitamente otro
  idioma. Los identificadores del código van en inglés por convención, salvo que el
  usuario o el enunciado indiquen otra cosa.
- **Todo lo documentado sale del código real.** No inventes comandos, rutas,
  endpoints ni variables; lo que no se pueda confirmar se marca `TODO: verificar`.
- **Nunca subas secretos.** `.env` va en `.gitignore`; se versiona `.env.example`.
- **Lo que otros pueden ver se confirma justo antes**: crear un repositorio y hacer
  push requieren un "sí" explícito en ese momento, aunque el cuestionario ya lo haya
  previsto.

## Entorno

- **Archivos de la skill**: las rutas `references/` y `scripts/` son relativas a la
  carpeta de este SKILL.md (en Claude Code aparece como "Base directory for this
  skill"). En los comandos, `<skill>` representa esa ruta.
- **Python 3.10 o superior** para los scripts. Usa el ejecutable que exista:
  `python` en Windows, `python3` en macOS y Linux.
- **Preguntas**: si existe la herramienta `AskUserQuestion`, úsala. Si no, haz las
  mismas preguntas en el chat como lista numerada con opciones (a, b, c), marcando la
  recomendada, y espera la respuesta antes de seguir.
- **Aprobación del plan**: si la sesión está en modo de planeación (por ejemplo, el
  modo plan de Claude Code), presenta el plan con su herramienta de aprobación
  (`ExitPlanMode`); si no, preséntalo en el chat y espera un "sí" antes de crear
  archivos.

## Elegir el modo

| Situación | Modo | Qué seguir |
| --- | --- | --- |
| Carpeta vacía o pedido de algo nuevo | Nuevo | Fases 1 a 9 de este archivo |
| Hay código, pero no la documentación de esta skill | Existente | `references/proyecto-existente.md` |
| Ya existen `docs/arquitectura.md` y `docs/instalacion.md` y el proyecto avanzó | Actualización | `references/actualizacion.md` |

Si el usuario pide además funcionalidades nuevas sobre un proyecto existente, el
código nuevo pasa igual por la Fase 4 (planeación) y por los estándares de código.
Si no está claro qué modo aplica, pregúntalo.

## Fase 1: entender el pedido

1. Lee el pedido completo. Si hay un enunciado (PDF, docx, texto), léelo entero:
   suele traer requisitos obligatorios (lenguaje, patrón, base de datos, fecha y
   formato de entrega) que deciden muchas preguntas.
2. Revisa qué hay instalado cuando ayude a proponer el stack (`node --version`,
   `python --version`, `java --version`, `dotnet --version`).
3. Anota qué ya sabes y qué falta. Lo que el pedido o el enunciado ya responden **no
   se vuelve a preguntar**; solo se confirma en la ficha (Fase 3). Preguntar algo que
   el usuario ya dijo da la impresión de que no se le leyó.

## Fase 2: cuestionario de requerimientos

Máximo 4 preguntas por ronda, de 2 a 4 opciones cada una; el usuario siempre puede
escribir una respuesta propia. Haz las rondas en orden, omite lo ya resuelto y salta
las rondas que queden vacías.

Pon la opción recomendada primero, con "(Recomendada)" al final de la etiqueta, y
explica en una frase el trade-off de cada opción en lenguaje claro.

### Ronda 1: contexto y alcance

- **Tipo de proyecto**: web frontend, API/backend, full stack, móvil, escritorio, CLI.
- **Propósito**: trabajo académico, cliente, portafolio, uso personal. Cambia el
  nivel de documentación y el tono del README (un trabajo académico suele necesitar
  requerimientos formales y diagramas; un portafolio, capturas atractivas).
- **Stack**: 2-3 combinaciones coherentes con el tipo de proyecto, el enunciado y lo
  que haya instalado.
- **Persistencia**: sin base de datos, SQLite, PostgreSQL/MySQL, MongoDB, servicio
  gestionado (Firebase/Supabase).

### Ronda 2: repositorio y entrega

- **GitHub**: subir a un repositorio nuevo, solo repositorio git local, o no usar git.
- **Nombre del repositorio** (solo si se sube): 2-3 nombres en kebab-case, cortos y
  descriptivos (por ejemplo `gestor-inventario`, `inventory-manager`).
- **Visibilidad**: privado (recomendado para trabajos académicos en curso, para no
  facilitar copias) o público (portafolio).
- **Licencia**: MIT, Apache-2.0, sin licencia (todos los derechos reservados).

### Ronda 3: arquitectura

Lee `references/arquitecturas.md` y elige 2-3 arquitecturas que encajen con el tipo
de proyecto, el stack, el tamaño y el plazo. Preséntalas en una sola pregunta:

- La recomendada primero.
- En la descripción: cuándo conviene y su costo principal.
- En la vista previa (campo `preview` de `AskUserQuestion`, o un bloque de código si
  preguntas en el chat): el árbol de carpetas con el stack elegido.

En la misma ronda puedes preguntar por extras que cambian la estructura: pruebas
automatizadas, Docker, CI con GitHub Actions, autenticación.

### Ronda 4: documentación

- **Nivel**: esencial (README + arquitectura + instalación), completa (además
  requerimientos, referencia de API, modelo de datos, decisiones, pruebas) o
  académica (completa + casos de uso y diagramas UML en Mermaid).
- **Capturas**: se toman automáticamente cuando el proyecto lo permite; pregunta
  solo si hay pantallas concretas que el usuario quiera mostrar.

## Fase 3: ficha del proyecto

Muestra en el chat una ficha breve con todo lo decidido:

```
Proyecto:        <nombre legible>
Carpeta:         <ruta; por defecto una subcarpeta con el nombre del repositorio>
Tipo / stack:    <...>
Arquitectura:    <nombre> (motivo en una línea)
Persistencia:    <...>
Extras:          <pruebas, Docker, CI...>
Repositorio:     <github.com/<usuario>/<nombre>, privado | solo local | sin git>
Licencia:        <...>
Documentación:   <nivel> en español
Convenciones:    código en inglés, comentarios mínimos, sin emojis
```

Pide confirmación y corrige lo que el usuario cambie. En proyectos pequeños puedes
presentar la ficha y el plan (Fase 4) juntos y pedir una sola confirmación.

## Fase 4: planeación

No crees ningún archivo del proyecto hasta que el plan esté aprobado. El plan es
concreto (nombres reales de archivos, entidades y rutas) y proporcional al proyecto:
media página para algo pequeño; no lo infles.

1. **Alcance**: funcionalidades que entran, numeradas (`RF-01`...), y lo que queda
   fuera.
2. **Modelo de datos**: entidades, campos clave y relaciones (si hay persistencia).
3. **Contratos**: endpoints (método, ruta, entrada, salida), pantallas y navegación,
   o comandos de la CLI, según el tipo de proyecto.
4. **Estructura**: el árbol de archivos que se va a crear.
5. **Dependencias**: cada librería con su propósito. Pocas, mantenidas y solo si el
   stack no lo resuelve ya.
6. **Hitos**: el orden de implementación en partes verticales que se pueden probar
   solas (por ejemplo, "Hito 1: autenticación funcionando de punta a punta, con
   pruebas"). Lo primero es lo que más riesgo tiene o de lo que más depende.
7. **Pruebas**: qué se prueba y con qué herramienta.
8. **Riesgos y dudas abiertas**: lo que podría cambiar el plan.

Si durante la construcción el plan resulta equivocado (una librería no sirve, falta
una entidad), detente, explica el cambio y actualiza el plan antes de seguir. El plan
aprobado es la base de `docs/requerimientos.md` y `docs/arquitectura.md`.

## Fase 5: construcción

1. Lee `references/estandares-codigo.md` antes de escribir la primera línea.
2. Inicializa con las herramientas oficiales del stack cuando existan (`npm create
   vite@latest`, `dotnet new`, `django-admin startproject`...) y limpia el código de
   ejemplo que traen las plantillas.
3. Configura desde el principio el formateador y el linter del stack, `.gitignore`,
   `.env.example` si hay configuración, y los scripts para correr, construir, probar
   y revisar el estilo. Si el proyecto usa git, inicialízalo ahora (`git init -b
   main`, ver la sección 2 de `references/github.md`) para que el `.gitignore` ya
   proteja el primer commit.
4. Implementa por hitos, en el orden del plan. Al cerrar cada hito: ejecútalo, corre
   las pruebas y el linter, y si el proyecto usa git, haz un commit de ese hito.
5. Al terminar, haz una revisión propia de todo el código con la lista de
   comprobación de `references/estandares-codigo.md`, como lo haría un revisor de
   código antes de aprobar.
6. Ejecuta el proyecto completo. Si algo falla, corrígelo; no documentes como
   funcional algo que no corrió.

## Fase 6: documentación y capturas

1. Lee `references/documentacion.md` y genera los documentos del nivel elegido en
   `docs/`.
2. Lee `references/capturas.md` y toma las capturas en `docs/capturas/`. Revisa cada
   imagen antes de usarla: una captura de una página de error o en blanco es peor
   que no tener captura.
3. Lee `references/readme.md` y escribe el `README.md` con su plantilla.

## Fase 7: verificación

Ejecuta estos comandos desde la carpeta del proyecto (el tercero solo si usa git) y
corrige hasta que salgan limpios. En el modo existente, lo que aparezca en el código
o en los commits anteriores del usuario se reporta en lugar de corregirse (ver
`references/proyecto-existente.md`).

```bash
python "<skill>/scripts/check_emojis.py" .
python "<skill>/scripts/check_links.py" .
git log --format=%B | python "<skill>/scripts/check_emojis.py" -
```

- `check_emojis.py` revisa archivos de texto, o la entrada estándar con `-` (así se
  revisan los mensajes de commit).
- `check_links.py` revisa que cada imagen y enlace relativo de los `.md` exista y
  que las anclas (`#seccion`) apunten a un encabezado real.
- Comprueba también que `.env` y otros secretos aparecen como ignorados en
  `git status`, y que el linter y las pruebas pasan.

## Fase 8: publicación en GitHub (si se eligió)

Lee `references/github.md` y sigue sus pasos: verificar `git` y `gh`, preparar el
repositorio, mostrar al usuario nombre, visibilidad y archivos, pedir confirmación y
solo entonces crear el repositorio y hacer push. El inicio de sesión en GitHub lo
hace siempre el usuario; nunca pidas ni manejes contraseñas o tokens.

## Fase 9: entrega

Resume en el chat, sin pegar los documentos completos:

- Dónde quedó el proyecto y cómo correrlo (un comando).
- Enlace al repositorio, si se publicó.
- Documentos generados.
- Pendientes: capturas que no se pudieron tomar, `TODO: verificar`, funcionalidades
  fuera de alcance.
