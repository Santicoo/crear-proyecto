# crear-proyecto

Skill para Claude Code que lleva un proyecto de software desde el pedido hasta la
entrega: cuestionario de requerimientos, elección de arquitectura, plan aprobado,
código profesional, documentación técnica en español, README con capturas reales y
publicación en GitHub.

## Qué hace

| Modo | Cuándo | Resultado |
| --- | --- | --- |
| Nuevo | Pides un proyecto desde cero | Cuestionario, ficha, plan, construcción por hitos, documentación, README y repositorio |
| Existente | Ya tienes el código | Documentación y README del proyecto tal como está, sin reestructurar el código, y subida a GitHub |
| Actualización | Seguiste desarrollando después de documentar | Actualiza solo los documentos y capturas afectados y sube un commit de documentación |

Principios que sigue en todos los modos:

- No toma decisiones que te corresponden: stack, arquitectura, nombre y visibilidad
  del repositorio se preguntan, con una opción recomendada.
- No escribe código sin un plan aprobado.
- Código limpio: comentarios solo donde explican el porqué, linter y formateador
  configurados, sin código muerto ni registros de depuración.
- Cero emojis en el README, la documentación, los commits y el código.
- Todo lo documentado sale del código real; nada inventado.
- Pide confirmación antes de crear el repositorio y antes de cada push.

## Flujo del modo nuevo

| Fase | Qué ocurre | Requiere tu aprobación |
| --- | --- | :-: |
| 1. Entender el pedido | Lee el pedido y el enunciado, revisa qué hay instalado | |
| 2. Cuestionario | Hasta cuatro rondas: contexto, repositorio, arquitectura, documentación | Sí |
| 3. Ficha del proyecto | Resumen de todas las decisiones | Sí |
| 4. Planeación | Alcance, modelo de datos, contratos, estructura, dependencias, hitos y pruebas | Sí |
| 5. Construcción | Implementación por hitos, con linter, pruebas y un commit por hito | |
| 6. Documentación y capturas | Documentos en `docs/`, capturas reales y README | |
| 7. Verificación | Emojis, enlaces rotos, secretos, linter y pruebas | |
| 8. Publicación en GitHub | Crea el repositorio y hace push | Sí |
| 9. Entrega | Resumen, enlace y pendientes | |

## Requisitos

| Herramienta | Para qué | Obligatoria |
| --- | --- | :-: |
| [Claude Code](https://claude.com/claude-code) | Ejecutar la skill | Sí |
| Python 3.10 o superior | Scripts de verificación y capturas | Sí |
| Git | Repositorio local | Si usas git |
| [GitHub CLI](https://cli.github.com/) (`gh`) | Crear el repositorio y publicar | Recomendada |
| Microsoft Edge, Google Chrome o Chromium | Capturas automáticas de apps web | Recomendada |

Sin GitHub CLI la skill sigue funcionando: te pide crear el repositorio vacío en
github.com y se encarga del resto.

## Instalación

Clona el repositorio directamente en tu carpeta personal de skills.

macOS / Linux:

```bash
git clone https://github.com/Santicoo/crear-proyecto.git ~/.claude/skills/crear-proyecto
```

Windows (PowerShell):

```powershell
git clone https://github.com/Santicoo/crear-proyecto.git "$env:USERPROFILE\.claude\skills\crear-proyecto"
```

Para usarla solo en un proyecto, clónala en `.claude/skills/crear-proyecto` dentro de
ese proyecto. Claude Code la detecta al iniciar una sesión nueva.

Para actualizarla a la última versión:

```bash
git -C ~/.claude/skills/crear-proyecto pull
```

## Uso

Escribe `/crear-proyecto` seguido de lo que necesitas, o pídelo en lenguaje
natural:

```
/crear-proyecto sistema de inventario con React y Node para la materia de Ingeniería de Software
```

```
/crear-proyecto prepara para entregar el proyecto de esta carpeta y súbelo a GitHub
```

```
/crear-proyecto actualiza la documentación con los cambios nuevos
```

Para proyectos existentes, abre la sesión de Claude Code dentro de la carpeta del
proyecto.

## Contenido

```
crear-proyecto/
  SKILL.md                         flujo principal y fases
  README.md                        este documento
  references/
    arquitecturas.md               catálogo de arquitecturas por tipo de proyecto
    estandares-codigo.md           reglas de código profesional y lista de revisión
    documentacion.md               documentos técnicos por nivel
    readme.md                      plantilla del README
    capturas.md                    cómo tomar capturas según el tipo de proyecto
    github.md                      preparación y publicación del repositorio
    proyecto-existente.md          modo para proyectos ya hechos
    actualizacion.md               modo para actualizar la documentación
  scripts/
    check_emojis.py                detecta emojis en archivos o en la entrada estándar
    check_links.py                 detecta enlaces, imágenes y anclas rotas en Markdown
    capturas.py                    captura rutas de una app web con un navegador headless
```

Los scripts no tienen dependencias externas y se pueden usar por separado (en macOS
y Linux, con `python3`). Todos aceptan `--help`.

```bash
python scripts/check_emojis.py ruta/al/proyecto
python scripts/check_links.py ruta/al/proyecto
python scripts/capturas.py --base-url http://localhost:3000 --out docs/capturas "/=inicio"
```

## Personalización

- **Idioma de la documentación**: español por defecto. Si pides otro idioma en el
  mensaje, la skill lo respeta en ese proyecto.
- **Arquitecturas**: agrega o ajusta opciones en `references/arquitecturas.md`.
- **Plantilla del README**: edita `references/readme.md`.
- **Estándares de código**: ajusta `references/estandares-codigo.md` a las
  convenciones de tu equipo.

## Autor

**Santicoo** - [GitHub](https://github.com/Santicoo)

## Licencia

Todos los derechos reservados.
