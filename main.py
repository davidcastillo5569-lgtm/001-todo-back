import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

from todo import (
    list_tasks,
    get_task,
    create_task,
    update_task,
    delete_task,
    TaskNotFoundError,
    ValidationError,
)


CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
}


class TaskAPIHandler(BaseHTTPRequestHandler):
    def _send_cors_headers(self):
        for key, value in CORS_HEADERS.items():
            self.send_header(key, value)

    def _send_json(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self._send_cors_headers()
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))

    def _send_empty(self, status):
        self.send_response(status)
        self._send_cors_headers()
        self.end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self._send_cors_headers()
        self.end_headers()

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length == 0:
            return {}
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def _parse_path(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        qs = parse_qs(parsed.query)
        return path, qs

    def do_GET(self):
        path, qs = self._parse_path()

        if path == "/api/v1/tasks":
            completada_raw = qs.get("completada")
            completada = None
            if completada_raw:
                val = completada_raw[0].lower()
                if val == "true":
                    completada = True
                elif val == "false":
                    completada = False
            tasks = list_tasks(completada)
            self._send_json(200, tasks)

        elif path.startswith("/api/v1/tasks/"):
            task_id = path.split("/")[-1]
            try:
                task = get_task(task_id)
                self._send_json(200, task)
            except TaskNotFoundError as e:
                self._send_json(404, {"error": str(e)})

        else:
            self._send_json(404, {"error": "Ruta no encontrada"})

    def do_POST(self):
        path, _ = self._parse_path()

        if path == "/api/v1/tasks":
            try:
                body = self._read_body()
                titulo = body.get("titulo", "")
                descripcion = body.get("descripcion", "")
                task = create_task(titulo, descripcion)
                self._send_json(201, task)
            except ValidationError as e:
                self._send_json(400, {"error": str(e)})
            except json.JSONDecodeError:
                self._send_json(400, {"error": "JSON inválido"})
        else:
            self._send_json(404, {"error": "Ruta no encontrada"})

    def do_PUT(self):
        path, _ = self._parse_path()

        if path.startswith("/api/v1/tasks/"):
            task_id = path.split("/")[-1]
            try:
                body = self._read_body()
                task = update_task(
                    task_id,
                    titulo=body.get("titulo"),
                    descripcion=body.get("descripcion"),
                    completada=body.get("completada"),
                )
                self._send_json(200, task)
            except TaskNotFoundError as e:
                self._send_json(404, {"error": str(e)})
            except ValidationError as e:
                self._send_json(400, {"error": str(e)})
            except json.JSONDecodeError:
                self._send_json(400, {"error": "JSON inválido"})
        else:
            self._send_json(404, {"error": "Ruta no encontrada"})

    def do_DELETE(self):
        path, _ = self._parse_path()

        if path.startswith("/api/v1/tasks/"):
            task_id = path.split("/")[-1]
            try:
                delete_task(task_id)
                self._send_empty(204)
            except TaskNotFoundError as e:
                self._send_json(404, {"error": str(e)})
        else:
            self._send_json(404, {"error": "Ruta no encontrada"})

    def log_message(self, format, *args):
        pass


def main():
    port = 8000
    server = HTTPServer(("0.0.0.0", port), TaskAPIHandler)
    print(f"Servidor corriendo en http://0.0.0.0:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido")
        server.server_close()


if __name__ == "__main__":
    main()