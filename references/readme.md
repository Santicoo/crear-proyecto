# README profesional

El README es la portada del repositorio: en 10 segundos debe quedar claro qué es,
cómo se ve y cómo se corre. Se ve bien por estructura, capturas y diagramas, no por
adornos. **Sin emojis ni símbolos decorativos en ninguna parte**, incluidos títulos,
listas y badges (los badges de shields.io con logos de tecnologías sí están bien:
son imágenes, no emojis).

## Plantilla

Adapta las secciones al proyecto: quita las que no apliquen (por ejemplo, Variables
de entorno si no hay) en lugar de dejarlas vacías.

````markdown
<div align="center">

# Nombre del Proyecto

Descripción en una línea: qué hace y para quién.

![Licencia](https://img.shields.io/badge/licencia-MIT-blue)
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-20-339933?logo=nodedotjs&logoColor=white)

<img src="docs/capturas/principal.png" alt="Vista principal de Nombre del Proyecto" width="800">

</div>

## Tabla de contenidos

- [Descripción](#descripción)
- [Características](#características)
- [Capturas](#capturas)
- [Tecnologías](#tecnologías)
- [Arquitectura](#arquitectura)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Uso](#uso)
- [Variables de entorno](#variables-de-entorno)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Pruebas](#pruebas)
- [Documentación](#documentación)
- [Autor](#autor)
- [Licencia](#licencia)

## Descripción

Dos o tres párrafos cortos: el problema, la solución y el contexto (por ejemplo,
"Proyecto final de la asignatura X").

## Características

- **Gestión de productos**: crear, editar y eliminar con validación.
- **Autenticación**: registro e inicio de sesión con JWT.
- **Reportes**: exportación a PDF de ventas por periodo.

## Capturas

<table>
  <tr>
    <td align="center"><img src="docs/capturas/login.png" alt="Inicio de sesión" width="400"><br><sub>Inicio de sesión</sub></td>
    <td align="center"><img src="docs/capturas/panel.png" alt="Panel principal" width="400"><br><sub>Panel principal</sub></td>
  </tr>
</table>

## Tecnologías

| Capa | Tecnología |
| --- | --- |
| Frontend | React 18, Vite, Tailwind CSS |
| Backend | Node.js 20, Express |
| Base de datos | PostgreSQL 16 |
| Pruebas | Vitest, Supertest |

## Arquitectura

Una frase sobre la arquitectura elegida y enlace a `docs/arquitectura.md`.

```mermaid
flowchart LR
    Cliente[Cliente React] -->|HTTP/JSON| API[API Express]
    API --> Servicios[Capa de servicios]
    Servicios --> BD[(PostgreSQL)]
```

## Requisitos

- Node.js 20 o superior
- PostgreSQL 16

## Instalación

```bash
git clone https://github.com/usuario/nombre-repo.git
cd nombre-repo
npm install
cp .env.example .env
npm run dev
```

## Uso

Cómo se usa en lo esencial: URL local, credenciales de prueba si existen (las del
seed, nunca reales), comandos principales.

## Variables de entorno

| Variable | Descripción | Obligatoria | Ejemplo |
| --- | --- | :-: | --- |
| `DATABASE_URL` | Conexión a PostgreSQL | Sí | `postgresql://user:pass@localhost:5432/db` |

## Estructura del proyecto

```
src/
  features/     # funcionalidades agrupadas por dominio
  shared/       # componentes y utilidades comunes
docs/           # documentación técnica
```

## Pruebas

```bash
npm test
```

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Instalación detallada](docs/instalacion.md)
- [Referencia de la API](docs/referencia-api.md)

## Autor

**Nombre** - [GitHub](https://github.com/usuario)

## Licencia

Distribuido bajo la licencia MIT. Ver [LICENSE](LICENSE).
````

## Detalles que marcan la diferencia

- **Autor**: toma el nombre de `git config user.name` y el usuario de GitHub de
  `gh api user --jq .login`; si no hay, pregunta o deja la sección para que la
  complete el usuario.
- **Badges**: solo de tecnologías realmente usadas y con la versión real. Formato
  `https://img.shields.io/badge/<texto>-<versión>-<color>?logo=<slug>&logoColor=white`;
  los slugs de logos son los de simpleicons.org. No más de 4-6 badges.
- **Captura principal**: la pantalla más representativa, ancho 800. Si no hay
  ninguna captura posible (por ejemplo, una librería), sustitúyela por el diagrama de
  arquitectura o por un bloque con la salida real de un ejemplo de uso.
- **Capturas pendientes**: si una captura no se pudo tomar, no dejes una imagen
  rota (en GitHub se ve muy mal). Usa un comentario HTML invisible
  `<!-- CAPTURA PENDIENTE: docs/capturas/reportes.png - pantalla de reportes -->` y
  lístalo en la entrega.
- **Anclas de la tabla de contenidos**: GitHub genera el ancla en minúsculas,
  conservando tildes y cambiando espacios por guiones (`#variables-de-entorno`,
  `#descripción`). `scripts/check_links.py` verifica que coincidan con los títulos.
- **Licencia**: si se eligió "sin licencia", la sección dice "Todos los derechos
  reservados." y no enlaza a ningún archivo `LICENSE`.
- **Rutas relativas** para imágenes y documentos, para que funcionen en GitHub y en
  local.
- Si el proyecto está desplegado, agrega un enlace "Demo" bajo la descripción.
