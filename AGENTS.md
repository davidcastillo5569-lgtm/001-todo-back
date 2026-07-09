# To-Do App
Aplicación de lista de tareas básica en Python con almacenamiento en JSON.

## Estado actual
Trabajando en el **backend**. El frontend queda fuera del scope por ahora.
El objetivo es exponer una API REST que gestione las tareas y persista los datos en JSON.

## Stack
- Lenguaje: python 
- Framework / runtime: sin framework (scripts Python puros)
- Base de datos: json 
- Tests: unittest

## Comandos
- `python main.py` — arranca la app en local
- `python -m unittest discover` — ejecuta los tests (deben pasar antes de cada commit)
- `flake8 .` — revisa el estilo (antes de cada PR)
- N/A — no hay paso de build para este proyecto

## Arquitectura
Se usa un modelo **cliente-servidor**. El servidor expone una API REST y el cliente (CLI o HTTP) consume esos endpoints. Toda la lógica de negocio está del lado del servidor.

## Estructura del proyecto
- `main.py` — punto de entrada, menú e interacción con el usuario
- `todo.py` — lógica de negocio (crear, listar, completar, eliminar tareas)
- `storage.py` — lectura y escritura del archivo JSON
- `data/` — carpeta donde se guarda el archivo `tasks.json`
- `tests/` — tests unitarios con unittest

## Convenciones
- snake_case para variables y funciones; PascalCase para clases.
- Los tests van en `tests/` con el prefijo `test_`: `todo.py` → `tests/test_todo.py`.
- Manejo de errores con excepciones propias definidas en `todo.py`.
- Validar toda entrada del usuario antes de procesarla.

## No hagas
- No instalar dependencias externas sin avisar; el proyecto debe funcionar solo con la librería estándar.
- No tocar el archivo `tasks.json` directamente; toda escritura pasa por `storage.py`.
- No subir archivos `.env*` ni datos reales de usuarios al repositorio.
- No usar `eval()` ni `exec()` en ningún punto del código.

## Flujo de trabajo
- Antes de una tarea no trivial, propón un plan y espera mi OK.
- Una tarea a la vez; al terminar, dime qué cambiaste para que lo revise.
- Si no estás seguro al 80%, pregunta. No inventes.

## CORS
El servidor permite peticiones desde cualquier origen (`*`) para que el frontend pueda conectarse sin restricciones de navegador.

Headers que se envían en todas las respuestas:
- `Access-Control-Allow-Origin: *`
- `Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS`
- `Access-Control-Allow-Headers: Content-Type`

El servidor también maneja el preflight (`OPTIONS`) respondiendo con 204 y los headers correspondientes.

> En producción cambiar `*` por el dominio real del frontend.



Base URL: `/api/v1`

### GET /tasks
Devuelve la lista de todas las tareas.
- **Response 200**: array de objetos tarea.
- **Query params opcionales**: `?completada=true/false` para filtrar.

### GET /tasks/{id}
Devuelve una tarea por su ID.
- **Response 200**: objeto tarea.
- **Response 404**: tarea no encontrada.

### POST /tasks
Crea una nueva tarea.
- **Body**: `{ "titulo": string, "descripcion": string (opcional) }`
- **Response 201**: objeto tarea creada con `id` y `fecha_creacion` generados.
- **Validación**: `titulo` es obligatorio y no puede estar vacío.

### PUT /tasks/{id}
Edita una tarea existente.
- **Body**: `{ "titulo": string (opcional), "descripcion": string (opcional), "completada": boolean (opcional) }`
- **Response 200**: objeto tarea actualizada.
- **Response 404**: tarea no encontrada.
- **Nota**: solo se actualizan los campos que se envíen; el resto se mantiene igual.

### DELETE /tasks/{id}
Elimina una tarea por su ID.
- **Response 204**: eliminada correctamente, sin body.
- **Response 404**: tarea no encontrada.

---

### Estructura de una tarea (objeto JSON)
```json
{
  "id": "uuid-string",
  "titulo": "Comprar leche",
  "descripcion": "En el supermercado de la esquina",
  "completada": false,
  "fecha_creacion": "2026-07-09T10:00:00Z"
}
```

## Documentación
- Las tareas se guardan como lista de objetos JSON con los campos: `id`, `titulo`, `descripcion`, `completada`, `fecha_creacion`.
- Cada operación (crear, completar, eliminar) debe tener al menos un test unitario.