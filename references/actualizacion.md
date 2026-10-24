# Modo actualización

Para un proyecto que ya fue documentado con esta skill y siguió avanzando: "actualiza
la documentación", "sube los cambios nuevos", "agregué una función". El objetivo es
poner al día la documentación y el repositorio con **el mínimo de cambios**, sin
repetir lo que ya se decidió.

## Pasos

1. **No repitas el cuestionario.** Las decisiones ya están en el repositorio:
   remoto (`git remote -v`), visibilidad (`gh repo view --json visibility`),
   licencia (`LICENSE`), arquitectura (`docs/arquitectura.md` y el ADR 0001) y nivel
   de documentación (qué archivos hay en `docs/`). Muestra una ficha corta con eso y
   pregunta solo si hay algo nuevo que decidir.
2. **Averigua qué cambió desde la última documentación.** Busca el último commit que
   tocó `docs/` o el README y revisa lo posterior, más lo que no está commiteado:
   ```bash
   git log -1 --format=%H -- docs README.md
   git log --oneline <hash>..HEAD
   git diff --stat <hash>..HEAD
   git status
   ```
   Si el proyecto no usa git, compara las fechas de modificación del código contra
   las de `docs/`.
3. **Actualiza solo lo afectado.** Cada cambio se traduce en documentos concretos:

   | Cambio en el código | Documento |
   | --- | --- |
   | Endpoint o ruta nueva | `referencia-api.md` |
   | Tabla, campo o relación nueva | `modelo-datos.md` |
   | Variable de entorno nueva | `instalacion.md`, `.env.example`, README |
   | Módulo o carpeta nueva | `arquitectura.md`, Estructura del README |
   | Funcionalidad nueva | Características del README, `requerimientos.md` (pasa de pendiente a implementado), `manual-usuario.md` |
   | Dependencia o versión nueva | Tecnologías y badges del README, `instalacion.md` |
   | Decisión técnica importante | ADR nuevo en `docs/decisiones/` (no se edita el 0001) |

4. **Respeta lo que el usuario editó a mano.** Antes de reescribir un documento,
   léelo: conserva párrafos, enlaces y secciones que no generó esta skill y modifica
   solo las partes desactualizadas. Si la documentación y el código se contradicen,
   manda el código; si la documentación dice algo que el código no respalda,
   márcalo `TODO: verificar` en lugar de borrarlo.
5. **Capturas: retoma solo las de pantallas que cambiaron.** Las demás se dejan
   igual, para que el historial no se llene de imágenes idénticas. Las pantallas
   nuevas se agregan al README.
6. **Verificación** (Fase 7 de SKILL.md) sobre lo generado.
7. **Commit y push** siguiendo `github.md`: un commit propio de documentación
   (`docs: actualizar documentación con <resumen del cambio>`), separado del código
   del usuario. Antes del push muestra los archivos y espera confirmación. Nunca
   force push.
8. **Entrega**: qué documentos se actualizaron y por qué (un renglón por cambio),
   qué capturas se retomaron y qué quedó pendiente.

Si el cambio es tan grande que la arquitectura documentada ya no coincide con el
código (carpetas reorganizadas, otro framework, otra base de datos), dilo y propón
regenerar los documentos afectados completos en vez de parchearlos.
