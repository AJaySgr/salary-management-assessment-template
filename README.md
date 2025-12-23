# Incubyte Salary Management API

This repository contains a backend API implementation for the **Incubyte Salary Management Kata**.

The application is **API-only** (no UI) and is built following **Test-Driven Development (TDD)**, clean architecture principles, and production-ready coding practices.

---

##  Problem Overview

The API manages employees and provides:
- CRUD operations for employees
- Salary calculation based on country-specific deduction rules
- Salary metrics grouped by country and job title

All data is persisted in a **SQLite database**.

---

##  Tech Stack

- Node.js (ES6, async/await)
- Express.js
- SQLite
- Jest & Supertest
- MVC-based project structure

---

##  How to Run the Application
### Install dependencies
npm install
### Run the Application
npm start


Application runs on:
http://localhost:3000


##How to Run Tests
npm test


## Testing Approach

All tests are:
- Deterministic and fast
- Written before implementation
- Developed following a strict Test-Driven Development (TDD) cycle:
  **red → green → refactor**

The commit history reflects incremental test-first development.

## All tests are:

- Deterministic and fast
- Written before implementation
- Following strict TDD (red → green → refactor)

##  API Routes
## ---Employee CRUD Endpoints---###

| Method | Route            | Description              |
|------|------------------|--------------------------|
| POST | /employees       | Create a new employee    |
| GET  | /employees       | Get all employees        |
| GET  | /employees/:id   | Get employee by ID       |
| PUT  | /employees/:id   | Update employee details  |
| DELETE | /employees/:id | Delete employee          |


### --- Salary Calculation Endpoint --- ## 
- Method	  Route	                  Description
- GET	    /employees/:id/salary	     Calculate net salary and deductions

### --- Salary Deduction Rules --- ## 

- India → 10% TDS
- United States → 12% TDS

All other countries → No deductions (net = gross)

## ---  Salary Metrics Endpoints --- ##
- Method	      Route	                                Description
- GET	      /employees/metrics/country/:country	      Min, max, avg salary for a country
- GET	      /employees/metrics/job/:job	              Average salary for a job title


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
