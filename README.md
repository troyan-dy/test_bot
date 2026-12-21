# test_bot

Minimal FastAPI demo web service with Docker support, `wemake-python-styleguide` linting, and `pytest` tests.

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Returns `{"Hello": "World"}`. |
| `GET` | `/items/{item_id}` | Returns `{"item_id": <int>, "q": <str \| null>}` (optional query parameter `q`). |
| `GET` | `/docs` | Interactive OpenAPI (Swagger UI) documentation. |

## Quick Start

### Local

Requires Python 3.12+ (Docker image and CI target Python 3.14).

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.app:app --reload
```

### Docker

```bash
docker build -t test-bot .
docker run --rm -p 8000:8000 test-bot
```

Then open http://127.0.0.1:8000/ or http://127.0.0.1:8000/docs.

## Development

Install development dependencies and run lint and tests:

```bash
pip install -r requirements-dev.txt
make lint
make test
```

## License

Apache License 2.0 — see [LICENSE](LICENSE).
