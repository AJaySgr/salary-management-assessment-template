# Incubyte Salary Management API

This repository contains a backend API implementation for the **Incubyte Salary Management Kata**.

The application is **API-only** (no UI) and is built following **Test-Driven Development (TDD)**, clean architecture principles, and production-ready coding practices.

---

## 📌 Problem Overview

The API manages employees and provides:
- CRUD operations for employees
- Salary calculation based on country-specific deduction rules
- Salary metrics grouped by country and job title

All data is persisted in a **SQLite database**.

---

## 🛠 Tech Stack

- **Language**: Python 3.11
- **Framework**: FastAPI
- **ORM**: SQLAlchemy
- **Database**: SQLite
- **Testing**: Pytest
- **Server**: Uvicorn
- **Architecture**: MVC-inspired (Routes, Services, Models, Schemas)

---

## 📝 Features

- Create and manage users
- JWT authentication (HS256)
- Password hashing with bcrypt
- SQLite database (can be switched to Postgres later)
- Pydantic for request/response validation
- Logging in JSON style
- Fully tested with Pytest and FastAPI TestClient
- Test-Driven Development workflow | TDD  -> Tests first → implementation → refactor |


## ▶️ How to Run the Application


### Install dependencies
```bash
pip install -r requirements.txt

### Run the Application
uvicorn app.main:app --reload


Application runs on: http://localhost:8000


🧪 How to Run Tests
pytest


🧠 Testing Approach (TDD)

All tests are:
Deterministic and fast
Written before implementation
Developed following a strict Test-Driven Development cycle:
RED → GREEN → REFACTOR

The git commit history reflects incremental, test-first development.
Test coverage includes:
Employee CRUD operations
Salary calculation logic
Salary metrics and edge cases

🚀 API Routes

🔹 Employee CRUD Endpoints
| Method | Route           | Description             |
| ------ | --------------- | ----------------------- |
| POST   | /employees      | Create a new employee   |
| GET    | /employees/{id} | Get employee by ID      |
| PUT    | /employees/{id} | Update employee details |
| DELETE | /employees/{id} | Delete employee         |

🔹 Salary Calculation Endpoint
| Method | Route                  | Description                         |
| ------ | ---------------------- | ----------------------------------- |
| GET    | /employees/{id}/salary | Calculate net salary and deductions |

Salary Deduction Rules
India → 10% TDS
United States → 12% TDS
All other countries → No deduction (net = gross)

🔹 Salary Metrics Endpoints
| Method | Route                          | Description                     |
| ------ | ------------------------------ | ------------------------------- |
| GET    | /employees/metrics/country/{country}     | Min, max, avg salary by country |
| GET    | /employees/metrics/job-title/{job_title} | Average salary by job title     |

📄 Employee Data Model

## Employee Data Model

- An employee record contains:
1. id
2. fullName
3. jobTitle
4. country
5. salary

## AI Usage Disclosure

AI tools (ChatGPT) were used intentionally to:
- Scaffold initial project structure
- Generate test case ideas following TDD
- Review edge cases and API contracts
- Improve documentation clarity

All business logic, test flows, and architectural decisions were reviewed, validated, and refined manually.




