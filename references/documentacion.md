# Documentación del software

Todo en español, en `docs/`, enlazado desde el README. Cada afirmación debe poder
comprobarse en el código. Frases cortas, sin relleno y sin emojis.

## Documentos por nivel

| Archivo | Esencial | Completa | Académica |
| --- | :-: | :-: | :-: |
| `docs/arquitectura.md` | Sí | Sí | Sí |
| `docs/instalacion.md` | Sí | Sí | Sí |
| `docs/requerimientos.md` | | Sí | Sí |
| `docs/referencia-api.md` (si hay API) | | Sí | Sí |
| `docs/modelo-datos.md` (si hay BD) | | Sí | Sí |
| `docs/pruebas.md` | | Sí | Sí |
| `docs/decisiones/0001-<tema>.md` | | Sí | Sí |
| `docs/manual-usuario.md` (si hay UI) | | Sí | Sí |
| `docs/casos-de-uso.md` | | | Sí |
| Diagramas UML (clases, secuencia, casos de uso) | | | Sí |

## Contenido de cada documento

### arquitectura.md
- Visión general en un párrafo: qué hace el sistema y sus piezas.
- Diagrama de componentes en Mermaid (`flowchart` o `C4Context` si aporta).
- Arquitectura elegida y por qué (enlaza al ADR 0001 si existe).
- Estructura de carpetas comentada (árbol con una línea por carpeta relevante).
- Flujo principal de punta a punta con un diagrama de secuencia en Mermaid.
- Dependencias externas (BD, APIs, servicios) y cómo se configuran.

### instalacion.md
- Requisitos con versiones exactas (las que se usaron al construir).
- Pasos numerados, cada comando en su bloque de código.
- Tabla de variables de entorno: nombre, descripción, obligatoria, ejemplo.
- Cómo correr en desarrollo, cómo construir para producción, cómo correr pruebas.
- Problemas comunes que aparecieron al construir y su solución.

### requerimientos.md
- Parte del alcance del plan aprobado y conserva sus mismos identificadores, para
  que plan, documentación y entrega hablen de lo mismo.
- Requerimientos funcionales con identificador: `RF-01`, `RF-02`... Cada uno con
  descripción, prioridad (alta/media/baja) y estado (implementado / pendiente).
- Requerimientos no funcionales: `RNF-01`... (rendimiento, seguridad, usabilidad,
  compatibilidad), cada uno medible cuando sea posible.
- Alcance y lo que queda fuera de alcance.
- Si vienen de un enunciado, conserva la redacción del enunciado y referencia la
  sección original.

### referencia-api.md
Por cada endpoint: método y ruta, descripción, autenticación, parámetros (tabla),
cuerpo de ejemplo, respuesta de ejemplo y códigos de error. Agrupa por recurso. Si el
framework genera OpenAPI/Swagger, enlázalo y menciona la ruta (`/docs`, `/swagger`).

### modelo-datos.md
- Diagrama entidad-relación en Mermaid (`erDiagram`).
- Tabla por entidad: campo, tipo, restricciones, descripción.
- Cómo se crean las tablas (migraciones, seeders) y cómo cargar datos de prueba.

### pruebas.md
- Estrategia: qué se prueba (unitarias, integración, e2e) y con qué herramienta.
- Comando para correrlas y resultado real de la última ejecución (número de pruebas
  y si pasaron). No reportes resultados que no se ejecutaron.
- Cobertura si la herramienta la da.

### decisiones/NNNN-tema.md (ADR)
Formato corto: Contexto, Decisión, Alternativas consideradas, Consecuencias. El ADR
0001 registra la arquitectura elegida en el cuestionario y las alternativas que se
descartaron; así queda constancia de por qué se eligió. En un proyecto existente,
el ADR 0001 describe la arquitectura detectada sin inventar alternativas ni motivos
que nadie registró; si se desconocen, se dice.

### manual-usuario.md
Tareas principales paso a paso, cada una con su captura de `docs/capturas/`.
Escrito para quien usa la app, no para quien la programa.

### casos-de-uso.md (nivel académico)
Diagrama de casos de uso en Mermaid (`flowchart` con actores) y una ficha por caso:
actor, precondiciones, flujo principal, flujos alternos, postcondiciones.

## Reglas de estilo

- Mermaid para todos los diagramas: GitHub los renderiza sin imágenes extra.
- Enlaces relativos entre documentos (`[Instalación](instalacion.md)`).
- Bloques de código con lenguaje (`bash`, `json`, `ts`...).
- Valores de ejemplo para secretos (`tu_clave_aqui`), nunca reales.
- Al final de cada documento, nada de "generado por IA" ni firmas automáticas.
