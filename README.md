# User Service

A FastAPI-based User Management microservice with JWT authentication, SQLAlchemy ORM, and TDD workflow.

---

## 📝 Features

- Create and manage users
- JWT authentication (HS256)
- Password hashing with bcrypt
- SQLite database (can be switched to Postgres later)
- Pydantic for request/response validation
- Logging in JSON style
- Fully tested with Pytest and FastAPI TestClient
- Test-Driven Development workflow

---

## ⚡ Tech Stack

| Concern             | Choice                                  |
| ------------------- | --------------------------------------- |
| Framework           | FastAPI                                 |
| ORM                 | SQLAlchemy                              |
| DB                  | SQLite                                  |
| Auth                | JWT (HS256)                             |
| Password Encryption | bcrypt                                  |
| Request Validation  | Pydantic                                |
| Logging             | Python logging (JSON-style)             |
| Testing             | Pytest + FastAPI TestClient             |
| TDD                 | Tests first → implementation → refactor |

---

## Project Setup

1. Clone the repository:

```bash
git clone <repo_url>
cd user-service
