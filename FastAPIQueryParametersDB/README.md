# FastAPI Query Parameters and Database

This project contains two independent FastAPI applications:

- `query_parameters.py` demonstrates student search, filtering, pagination, and query parameter validation using in-memory sample data.
- `database_connection.py` provides student CRUD endpoints backed by MySQL and SQLAlchemy.

## Setup

From this directory, install the dependencies:

```shell
pip install -r requirements.txt
```

Run the query parameters API:

```shell
uvicorn query_parameters:app --reload
```

Run the database API separately. Configure `DATABASE_URL` in the environment or copy `.env.example` to `.env` and update it for your MySQL database:

```shell
uvicorn database_connection:app --reload
```

The database API creates the `students` table when it starts. Both APIs provide interactive documentation at `/docs`.
