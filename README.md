# 🚀 Internship Backend (Clean Architecture)

Modern FastAPI backend built with **Clean Architecture** principles, ensuring high maintainability, total separation of concerns, and robust testability using the **Dishka** DI container.

## 📑 Table of Contents

1. [Architecture](#architecture)
2. [Tech Stack](#tech-stack)
3. [Prerequisites](#prerequisites)
4. [Quick Start](#quick-start)
5. [Development Standards](#development-standards)
6. [Database & Migrations](#database--migrations)
7. [Testing](#testing)

---

## 🏗 Architecture

The project follows the Dependency Rule: outer layers depend on inner layers, but the domain remains pure and independent.

```text
src/
├── domain/         # Core business entities and logic (Library-independent)
├── application/    # Business scenarios (Use Cases) and Interfaces (Protocols)
├── infrastructure/ # Technical implementations (DB, Redis, Auth, External APIs)
├── presentation/   # Presentation layer (FastAPI routers, DTOs, Schemas)
└── bootstrap/      # Application orchestration (DI Container, Config, Factory)
```

### Key Concepts:

- **Use Cases**: Each business action is encapsulated in a single scenario class.
- **Inversion of Control**: The application interacts with databases and external services only through interfaces (Protocols).
- **DI via Dishka**: All dependencies are automatically wired in a single location, allowing easy mocking for tests.

---

## 🛠 Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **DI Container**: [Dishka](https://github.com/reagento/dishka)
- **Database (ORM)**: [SQLAlchemy 2.0](https://www.sqlalchemy.org/) (Async)
- **Migrations**: [Alembic](https://alembic.sqlalchemy.org/)
- **Cache**: [Redis](https://redis.io/) (asyncio)
- **Validation**: [Pydantic V2](https://docs.pydantic.dev/)
- **Package Manager**: [uv](https://github.com/astral-sh/uv)

---

## 📋 Prerequisites

- Python 3.14+
- Docker & Docker Compose
- `uv` (recommended) or `pip`

---

## ⚡ Quick Start

### 1. Configure Environment

Copy the sample environment file and fill in your credentials:

```bash
cp .env.sample .env
```

### 2. Run via Docker (Recommended)

Build and start all services (PostgreSQL, Redis, API):

```bash
make up
```

The API documentation will be available at [http://localhost:8000/docs](http://localhost:8000/docs).

### 3. Local Development

Install dependencies and run the server locally:

```bash
uv sync
make run
```

---

## 🗄 Database & Migrations

The project uses Alembic for asynchronous migrations integrated with SQLAlchemy.

- **Create Migration**: `make migration m="description"`
- **Apply Migrations**: `make migrate`
- **Rollback**: `make downgrade`

---

## 🧪 Development Standards

We enforce strict quality standards to maintain a clean codebase:

1.  **Documentation**: Use **Google Style** for all docstrings.
2.  **Imperative Mood**: The first line of a docstring must start with an imperative verb (Ruff rule `D401`).
    - _Bad_: `"""Returns the user status."""`
    - _Good_: `"""Return the user status."""`
3.  **Type Safety**: Strictly enforced via **Pyright**. Use type hints for all function signatures.
4.  **Linting**: Run `ruff` to verify code style and documentation.
    ```bash
    make lint
    ```

---

## 🔍 Testing

The testing suite is divided into Unit and Integration tests using `pytest-asyncio`.

- **Run All Tests**: `make test`
- **Unit Tests**: Fast tests for business logic using Mocks.
- **Integration Tests**: End-to-end tests verifying DB and Redis connectivity inside Docker.

---

### Management Commands

- `make logs` — View application logs.
- `make down` — Stop and remove containers.
- `make destroy` — Completely remove containers and persistent volumes.
