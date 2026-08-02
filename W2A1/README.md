# Task API

A small in-memory CRUD API for managing a to-do list, built with FastAPI as part of the W2 · A1 assignment. Tasks live only in memory — restarting the server resets them to the three seed tasks.

## Run it

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
cd w2a1
uv run uvicorn main:app --port 8000
```

The API is now on `http://localhost:8000`, and interactive Swagger docs are at `http://localhost:8000/docs`.

## Endpoints

| Method | Path          | Description                              | Success | Errors |
|--------|---------------|-------------------------------------------|---------|--------|
| GET    | `/`           | API info                                  | 200     | -      |
| GET    | `/health`     | Health check                              | 200     | -      |
| GET    | `/tasks`      | List all tasks                            | 200     | -      |
| GET    | `/tasks/{id}` | Get a single task                         | 200     | 404 unknown id |
| POST   | `/tasks`      | Create a task from `{ "title": "..." }`   | 201     | 400 missing/empty title |
| PUT    | `/tasks/{id}` | Update a task's `title` and/or `done`     | 200     | 400 invalid body, 404 unknown id |
| DELETE | `/tasks/{id}` | Delete a task                             | 204     | 404 unknown id |

## Example

```
$ curl -i http://localhost:8000/tasks/1
HTTP/1.1 200 OK
date: Sun, 02 Aug 2026 21:30:53 GMT
server: uvicorn
content-length: 44
content-type: application/json

{"id":1,"title":"Wash clohtes","done":false}
```

## Swagger UI

![Swagger UI screenshot](docs/swagger-screenshot.png)


## The mortality experiment

Tasks are stored in a plain Python list in memory. Every time the server restarts, that list is re-initialized to the three seed tasks — anything created, updated, or deleted while the server was running is gone.
