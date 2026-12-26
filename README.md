# orders-api-fastapi-postgres
Orders API: FastAPI + PostgreSQL with Docker Compose
# Orders API: FastAPI + PostgreSQL with Docker Compose

A practice REST API that stores orders in PostgreSQL, with the API and database running in separate containers.

## What I built
- Endpoints to create and fetch orders (`main_db.py`)
- Input validation with Pydantic and 404 handling
- Automatic table creation on startup
- A Dockerfile for the API
- Docker Compose to run the API and PostgreSQL together
- A database health check, so the API starts after the database is ready
- A named volume, so data survives container restarts
- Queries run with `psql`

## Run it
```bash
docker compose up --build -d
docker compose ps
```
API docs: http://localhost:8000/docs

## Query the database
```bash
docker compose exec db psql -U postgres -c "SELECT * FROM orders;"
```

## Stop it
```bash
docker compose down      # keeps data
docker compose down -v   # deletes data
```

## Troubleshooting I worked through
- `Dockerfile: no such file`: created it in the project folder
- `payment.py: not found`: removed the missing file from `COPY`
- `uvicorn: executable file not found`: fixed `requirements.txt` and rebuilt

## Note
The password in `compose.yaml` is for local practice only.

## Next steps
Database version of update and delete, tests, Kubernetes, GKE and CI/CD




screenshots :

<img width="3360" height="1256" alt="image" src="https://github.com/user-attachments/assets/9011263e-df7a-49cd-ab40-9be27f115af8" />

<img width="3360" height="2056" alt="image" src="https://github.com/user-attachments/assets/eeed29f9-66d5-48e5-8628-720f72a9d68d" />


