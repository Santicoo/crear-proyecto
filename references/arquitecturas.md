# Catálogo de arquitecturas

Úsalo en la Ronda 3 para elegir 2-3 opciones. No copies el catálogo entero al
usuario: filtra por tipo de proyecto y recomienda una según los criterios.

## Contenido

1. Criterios para recomendar
2. Web frontend
3. API / backend
4. Full stack
5. Móvil
6. Escritorio
7. CLI y scripts

## 1. Criterios para recomendar

Recomienda la opción **más simple que cubra los requisitos**. Una arquitectura
elaborada en un proyecto pequeño añade carpetas e indirección sin beneficio y es más
difícil de explicar en una sustentación.

| Factor | Inclina hacia |
| --- | --- |
| El enunciado exige un patrón (MVC, capas, hexagonal) | Ese patrón, siempre; recomiéndalo y explica que lo pide el enunciado |
| Proyecto pequeño, plazo corto, una persona | Capas / MVC / por features simple |
| Varias entidades con reglas de negocio reales | Por módulos de dominio, Clean / hexagonal |
| Se van a cambiar proveedores (BD, pagos, correo) | Hexagonal (puertos y adaptadores) |
| Portafolio que se quiere mostrar como "senior" | Clean / hexagonal bien aplicada, con pruebas |
| Equipo de varias personas | Por features o módulos, para repartir trabajo sin conflictos |

Microservicios casi nunca son la recomendación para un trabajo o proyecto individual:
multiplican despliegue, red y depuración. Ofrécelos solo si el enunciado los pide.

## 2. Web frontend (React, Vue, Angular, Svelte)

**Por features** (recomendada en la mayoría de casos)
Cada funcionalidad agrupa sus componentes, hooks, servicios y tipos. Escala bien y
se entiende rápido.
```
src/
  app/            # rutas, layout, providers
  features/
    auth/
      components/
      hooks/
      services/
    products/
  shared/
    components/   # UI reutilizable
    lib/          # utilidades, cliente HTTP
  styles/
```

**Por tipo de archivo** (simple; para proyectos muy pequeños)
```
src/
  components/
  pages/
  hooks/
  services/
  utils/
```

**Atomic Design** (cuando el foco es un sistema de componentes o UI muy visual)
```
src/
  components/
    atoms/
    molecules/
    organisms/
    templates/
  pages/
```

## 3. API / backend (Express, NestJS, FastAPI, Django, Spring, .NET)

**Capas / MVC** (recomendada para CRUD y plazos cortos)
Controlador recibe la petición, servicio aplica reglas, repositorio accede a datos.
```
src/
  controllers/
  services/
  repositories/
  models/
  routes/
  middlewares/
  config/
tests/
```

**Por módulos de dominio** (recomendada con varias entidades y reglas)
Cada módulo contiene sus propias capas. Es lo que NestJS y Django proponen.
```
src/
  modules/
    users/
      users.controller
      users.service
      users.repository
      users.model
    orders/
  shared/
  config/
```

**Clean / hexagonal** (lógica de negocio importante o proveedores intercambiables)
El dominio no depende de frameworks; la infraestructura implementa interfaces.
```
src/
  domain/          # entidades, reglas, interfaces (puertos)
  application/     # casos de uso
  infrastructure/  # BD, HTTP externos, correo (adaptadores)
  presentation/    # controladores, rutas, DTOs
tests/
```

## 4. Full stack

**Monorepo con carpetas `client/` y `server/`** (recomendada para un trabajo o portafolio)
Un solo repositorio, un README, despliegue por separado.
```
client/   # frontend con su arquitectura
server/   # backend con su arquitectura
docs/
```

**Framework full stack** (Next.js, Nuxt, SvelteKit, Django con plantillas)
Menos piezas; ideal si no se exige una API separada.
```
src/
  app/          # rutas y páginas (incluye rutas de API)
  components/
  lib/          # acceso a datos, servicios
  types/
```

**Monorepo con workspaces** (pnpm/npm workspaces, Turborepo) para compartir tipos o
paquetes entre apps; solo si hay más de dos apps o código compartido real.

## 5. Móvil (Flutter, React Native, Kotlin, Swift)

**MVVM** (recomendada; la que proponen Android y Flutter oficialmente)
```
lib/ (o src/)
  data/         # repositorios, fuentes remotas y locales
  models/
  viewmodels/   # estado y lógica de presentación
  views/        # pantallas y widgets
  core/         # tema, rutas, utilidades
```

**Clean por features** (apps grandes o con mucha lógica offline)
```
lib/
  features/
    auth/
      data/
      domain/
      presentation/
  core/
```

## 6. Escritorio (Electron, Tauri, JavaFX, WPF, Python con Tkinter/Qt)

**MVC / MVVM** según el toolkit (WPF y Qt favorecen MVVM; JavaFX y Tkinter, MVC).
```
src/
  models/
  views/
  controllers/   (o viewmodels/)
  services/
  resources/
```

Para Electron/Tauri: separar `main/` (proceso principal), `preload/` y `renderer/`
(que sigue la arquitectura de frontend).

## 7. CLI y scripts

**Comandos + núcleo** (recomendada)
```
src/<paquete>/
  cli.py (o index.ts)   # parseo de argumentos
  commands/             # un archivo por comando
  core/                 # lógica reutilizable sin dependencia de la CLI
tests/
```

**Script único** solo si cabe en un archivo legible (menos de ~300 líneas) y no se
va a crecer.
