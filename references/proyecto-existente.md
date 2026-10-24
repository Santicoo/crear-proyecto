# Modo proyecto existente

Cuando el proyecto ya está hecho (total o parcialmente), el objetivo cambia: no es
construir, es **documentarlo, prepararlo y entregarlo sin romper lo que funciona**.

## Pasos

1. **Reconoce el proyecto**: estructura (sin `node_modules`, `.git`, `dist`, `venv`
   y similares), manifiestos (`package.json`, `requirements.txt`, `pyproject.toml`,
   `pom.xml`, `build.gradle`, `*.csproj`, `go.mod`...), stack, cómo se ejecuta, base
   de datos, documentación existente y estado de git (`git status`, `git remote -v`,
   `git log --oneline -5`).
2. **Describe la arquitectura tal como es.** No la reorganices: mover carpetas en un
   proyecto terminado rompe imports y puede invalidar una entrega. Si ves problemas
   serios (secretos en el código, dependencias vulnerables, capas mezcladas),
   menciónalos como sugerencias en la entrega, sin aplicarlos.
3. **Cuestionario reducido.** Omite las rondas de stack y arquitectura (ya las
   decidió el código). Pregunta solo:
   - Repositorio (Ronda 2), teniendo en cuenta si ya hay un remoto.
   - Documentación (Ronda 4).
   - Qué hacer con el README actual, si existe: reemplazarlo con la plantilla o
     mejorarlo conservando su contenido.
4. **Ficha.** En lugar de "Arquitectura" pon "Arquitectura detectada" y agrega
   "Cambios al código: ninguno", salvo los archivos de soporte que falten
   (`.gitignore`, `.env.example`, `LICENSE`), que se listan uno por uno.
5. **Sin Fase 4 ni Fase 5** (no hay nada que planear ni construir), salvo que el
   usuario pida también funcionalidades nuevas: en ese caso, esas funcionalidades sí
   pasan por planeación y por `estandares-codigo.md`, y el código nuevo sigue las
   convenciones que ya tiene el proyecto.
6. **Ejecuta el proyecto antes de documentar**, para confirmar que corre y para
   poder tomar capturas. Si no corre, avisa al usuario antes de seguir; documentar
   instrucciones de instalación que no funcionan es peor que no tenerlas.
7. **Continúa con las Fases 6 a 9** de SKILL.md.

## Código del usuario

El código ya escrito es del usuario; esta skill no lo reescribe por su cuenta. Si
tiene emojis (en la interfaz, la consola o los comentarios), comentarios excesivos o
código de depuración, repórtalo en la entrega con la ubicación (`archivo:línea`) y
pregunta si quiere que se limpie. Lo que esta skill genere (documentos, README,
commits) sí sale siempre sin emojis.

Al correr `check_emojis.py` en este modo, los hallazgos dentro del código del
usuario se reportan, no se corrigen; los hallazgos en archivos que generó la skill sí
se corrigen. Lo mismo con los mensajes de commits anteriores: se reportan, pero el
historial nunca se reescribe para quitarlos.
