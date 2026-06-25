# Práctica Agente - Mundial 2026

Aplicación fullstack con FastAPI y SQLite para administrar equipos, jugadores y
simular el Mundial 2026.

## Ejecutar

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

Abrir:

```text
http://127.0.0.1:8000
```

## Endpoints principales

- `GET /teams`
- `POST /teams`
- `GET /players`
- `POST /players`
- `POST /simulator/run`

Por defecto, la base usa `worldcup.db`. En CI/CD se configura
`DATABASE_URL=sqlite:///:memory:` para ejecutar cada pipeline desde un estado limpio.

## Verificaciones locales

```powershell
pip install -r requirements-dev.txt
ruff check .
pytest tests --cov=main --cov=database --cov=models --cov=repositories --cov=routers --cov=schemas --cov=services --cov-report=term-missing
docker build -t simulador-mundial .
```

## Pipeline CI/CD

El workflow `.github/workflows/ci.yml` ejecuta cinco jobs encadenados:

1. Ruff.
2. Pytest con cobertura.
3. Quality Gate de cobertura mínima del 80 %.
4. Build Docker, validación de Swagger y generación del resultado estático.
5. Deploy automático a GitHub Pages cuando el push llega a `main`.
