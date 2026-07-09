# To-Do App

API REST básica para gestionar una lista de tareas, construida en Python puro sin dependencias externas. Los datos se persisten en un archivo JSON local.

## Requisitos

- Python 3.8+

## Instalación

```bash
git clone <url-del-repo>
cd web
```

No hay dependencias que instalar, todo usa la librería estándar de Python.

## Uso

Arrancar el servidor:

```bash
python main.py
```

El servidor corre en `http://0.0.0.0:8000`.

## Endpoints

Base URL: `/api/v1`

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/tasks` | Listar todas las tareas |
| GET | `/tasks/{id}` | Obtener una tarea |
| POST | `/tasks` | Crear una tarea |
| PUT | `/tasks/{id}` | Editar una tarea |
| DELETE | `/tasks/{id}` | Eliminar una tarea |

Filtrar por estado: `GET /api/v1/tasks?completada=true`

### Ejemplo rápido

```bash
# Crear una tarea
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Comprar leche"}'

# Listar tareas
curl http://localhost:8000/api/v1/tasks

# Editar tarea (usar el id devuelto al crear)
curl -X PUT http://localhost:8000/api/v1/tasks/<id> \
  -H "Content-Type: application/json" \
  -d '{"completada": true}'

# Eliminar tarea
curl -X DELETE http://localhost:8000/api/v1/tasks/<id>
```

## Tests

```bash
python -m unittest discover
```

## Estructura

```
web/
├── main.py       # Servidor HTTP y handlers
├── todo.py       # Lógica de negocio
├── storage.py    # Lectura/escritura del JSON
├── data/         # Archivo tasks.json (generado automáticamente)
└── tests/        # Tests unitarios
```
