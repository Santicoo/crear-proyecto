# Estándares de código

La meta es código que un revisor con experiencia aprobaría sin pedir cambios: claro,
consistente y sin ruido. Quien lo lea (un profesor, un cliente, un reclutador)
debe poder entenderlo por sus nombres y su estructura, no por sus comentarios.

## Contenido

1. Comentarios
2. Nombres
3. Estructura
4. Tipado y validación
5. Errores y registros
6. Configuración y seguridad
7. Formato y linters
8. Dependencias
9. Pruebas
10. Proyectos existentes
11. Lista de comprobación final

## 1. Comentarios

Un comentario se justifica cuando explica **por qué** algo se hace de una forma que
no es evidente: una regla de negocio, una limitación de una librería externa, un
workaround, una decisión de rendimiento. Lo que el código hace debe decirlo el
propio código.

No escribas:

- Comentarios que narran la línea siguiente (`// guardar el usuario`, `# sumar 1`).
- Encabezados decorativos (`// ===== SERVICIOS =====`, `# ---- imports ----`).
- Comentarios de historial (`// agregado para el login`, `// antes era X`): eso es
  trabajo de git.
- Código comentado. Si no se usa, se borra.
- `TODO` sueltos. Lo pendiente se reporta en la entrega, no se esconde en el código.
- Docstrings que repiten la firma (`"""Obtiene el usuario por id."""` sobre
  `get_user_by_id`).

Docstrings y JSDoc van solo en la API pública cuando la convención del stack lo
espera (funciones exportadas de una librería, endpoints documentados con
anotaciones), y son breves.

Mal:
```ts
// Función para calcular el total
function calc(items: Item[]) {
  // recorrer los items
  let t = 0;
  for (const i of items) {
    t += i.price * i.qty; // sumar precio por cantidad
  }
  return t * 1.19; // multiplicar por 1.19
}
```

Bien:
```ts
const VAT_RATE = 0.19;

function calculateTotalWithVat(items: CartItem[]): number {
  const subtotal = items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  return subtotal * (1 + VAT_RATE);
}
```

## 2. Nombres

- Descriptivos, en inglés (salvo indicación contraria) y con la convención del
  lenguaje: `camelCase` en JS/TS/Java/Kotlin/Dart, `snake_case` en Python/Rust,
  `PascalCase` para clases, tipos y componentes.
- Funciones con verbo (`createOrder`, `fetch_products`); booleanos con `is`, `has`,
  `can`, `should`.
- Sin abreviaturas crípticas (`usr`, `tmp`, `data2`, `x`), salvo índices cortos de
  bucle.
- Números y cadenas con significado van en constantes con nombre, no sueltos.

## 3. Estructura

- Funciones cortas con una sola responsabilidad. Retornos tempranos en lugar de
  anidar condicionales.
- Respeta las capas de la arquitectura elegida: nada de consultas a la base de datos
  en controladores o componentes de UI, ni lógica de negocio en las vistas.
- Elimina la duplicación evidente, sin crear abstracciones para un único uso.
- Un archivo de más de unas 300 líneas suele pedir dividirse.
- Sin código muerto: imports, variables, funciones y archivos sin uso se eliminan,
  incluido el código de ejemplo que traen las plantillas del framework.

## 4. Tipado y validación

- En proyectos JavaScript, TypeScript en modo `strict` salvo que el enunciado lo
  impida; en Python, type hints. Sin `any` ni equivalentes salvo justificación.
- Valida la entrada en los bordes del sistema (peticiones HTTP, formularios,
  argumentos de CLI) con la herramienta del stack: zod, pydantic, class-validator,
  Bean Validation, FluentValidation.

## 5. Errores y registros

- Maneja los errores donde se pueda hacer algo útil con ellos. Nada de `catch`
  vacíos ni excepciones tragadas en silencio.
- En APIs, un formato único de error y códigos HTTP correctos (400 validación, 401
  sin autenticación, 403 sin permiso, 404 no encontrado, 409 conflicto, 500 error
  interno).
- Usa el logger del stack. Ningún `console.log`, `print` o `System.out.println` de
  depuración en la entrega.
- Mensajes de error para el usuario claros y sin detalles internos (trazas, SQL).

## 6. Configuración y seguridad

- La configuración sale de variables de entorno, centralizada en un único módulo que
  la valida al arrancar y falla con un mensaje claro si falta algo.
- Contraseñas con hash (bcrypt, argon2), consultas parametrizadas u ORM, CORS
  restringido a los orígenes necesarios, sin secretos en el código.

## 7. Formato y linters

Configura el formateador y el linter estándar del stack desde el inicio, agrega los
scripts para ejecutarlos y entrega con cero errores y cero advertencias.

| Stack | Formateador | Linter |
| --- | --- | --- |
| JavaScript / TypeScript | Prettier | ESLint |
| Python | Ruff (format) | Ruff |
| Java | Spotless con google-java-format | Checkstyle |
| Kotlin | ktlint | ktlint / detekt |
| C# / .NET | dotnet format | analizadores de .NET |
| Go | gofmt | go vet / staticcheck |
| Dart / Flutter | dart format | flutter analyze |
| PHP | Laravel Pint / PHP-CS-Fixer | PHPStan |

Si el framework ya trae una configuración (por ejemplo, la de ESLint de Vite o
Next.js), consérvala y ajústala en lugar de reemplazarla.

## 8. Dependencias

- Las mínimas necesarias, mantenidas y con versiones fijadas por el lockfile.
- No instales una librería para algo que se resuelve en pocas líneas o que ya trae
  el stack.
- Dependencias de desarrollo separadas de las de producción.

## 9. Pruebas

- Prueban la lógica de negocio y los casos borde, no el framework.
- Nombres que describen el comportamiento esperado
  (`returns 404 when the product does not exist`).
- Estructura Arrange-Act-Assert y datos de prueba explícitos en cada caso.

## 10. Proyectos existentes

En un proyecto que ya tiene código, la consistencia manda: el código nuevo sigue las
convenciones que el proyecto ya usa (nombres, formato, estructura, librerías),
aunque difieran de esta guía. Dos estilos mezclados en un mismo proyecto se ven peor
que cualquiera de los dos por separado.

## 11. Lista de comprobación final

Revisa todo el código del proyecto con esta lista antes de documentar:

- [ ] Sin comentarios que narran, encabezados decorativos, código comentado ni `TODO`
- [ ] Sin registros de depuración
- [ ] Sin imports, variables, funciones ni archivos sin uso
- [ ] Sin restos del código de ejemplo de las plantillas
- [ ] Nombres claros y en la convención del lenguaje
- [ ] Capas de la arquitectura respetadas
- [ ] Formateador y linter sin errores ni advertencias
- [ ] Pruebas pasando
- [ ] Configuración y secretos fuera del código
- [ ] Sin emojis (`check_emojis.py`)
