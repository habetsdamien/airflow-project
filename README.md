# Airflow Project

Projet portfolio [Apache Airflow](https://airflow.apache.org/) 3, géré avec [uv](https://docs.astral.sh/uv/).

## Installation

```bash
uv sync
cp .env.example .env
```

## Lancer Airflow

```bash
export AIRFLOW_HOME=$(pwd)
uv run --env-file .env airflow standalone
```

Interface : <http://localhost:8080>. L'utilisateur et le mot de passe s'affichent dans le terminal au premier lancement.

## Tests

```bash
export AIRFLOW_HOME=$(pwd)
uv run pytest
uv run ruff check
```

## Structure

```
dags/    DAGs Airflow
tests/   Tests
```
