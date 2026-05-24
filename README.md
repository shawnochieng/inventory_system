# Flask Inventory Management System

A robust, localized inventory management platform featuring an in-memory data store, full RESTful CRUD API capabilities, an interactive CLI Administrative frontend portal, integration with the external OpenFoodFacts database standard queries, and a comprehensive automated unit testing suite.

---

## Project Architecture & Dependencies

This system separates backend resource management logic from administrative execution interfaces:

*   **`app.py`**: Flask REST API web infrastructure running local data modification endpoints.
*   **`cli.py`**: Administrative shell workspace allowing data mutations and barcode product tracking.
*   **`test_app.py`**: Automated validation scripts leveraging `pytest` frameworks.
*   **`requirements.txt`**: Complete lists tracking system library dependencies.

---

## 🚀 Local Deployment Instructions

Follow these chronological terminal instructions to run the framework on your machine:

### 1. Environment Setup & Dependency Installation
Initialize your isolated Python virtual workspace, activate it, and install the verified tracking requirements:
```bash
# Install the necessary library files
pip install -r requirements.txt
```

### 2. Launch the Flask REST API Server
Start the core backend microservice tracking array locally on Port 5000:
```bash
python app.py
```
*Leave this terminal open to keep the web application runtime engine processing structural queries.*

### 3. Initialize the CLI Front-End Management Console
Open a separate, parallel terminal window and fire up the employee management portal:
```bash
python cli.py
```

---

## REST API Endpoint Guide

The Flask application maps the following explicit structural endpoints over standard JSON contracts:


| HTTP Method | Route Endpoint | Purpose / Functional Scope | Expected Response |
| :--- | :--- | :--- | :--- |
| **GET** | `/inventory` | Fetches the full current database tracking array. | `200 OK` + List Array |
| **GET** | `/inventory/<id>` | Retrieves a specific isolated product profile by unique ID. | `200 OK` / `404 Not Found` |
| **POST** | `/inventory` | Adds a manually created item into the global collection array. | `201 Created` + JSON Object |
| **PATCH** | `/inventory/<id>` | Modifies existing local price variables or store stock levels. | `200 OK` + Modified Object |
| **DELETE** | `/inventory/<id>` | Erases an entry entirely out of structural system tracking. | `200 OK` Confirmation Message |
| **GET** | `/inventory/lookup/<barcode>` | Queries external OpenFoodFacts global tracking matrices. | `200 OK` / `404 Not Found` |

---

## Automated Testing Protocol

Verify server reliability, endpoint constraints, mock response handlers, and structural array calculations using the `pytest` engine:

```bash
# Run the complete automated assertion matrix
pytest test_app.py -v
```

---

## For the Git Branching

This project adheres to professional industry workflows by keeping feature integrations strictly separated into decoupled tracking nodes before staging pushes to production lines:

*   `main`: Houses completely stable, production-ready source code.
*   `feature-api`: Isolated workspace handling backend network patterns and core routing engines.
*   `feature-cli`: Isolated node handling interface prompt systems and text inputs.
*   `feature-tests`: Dedicated sandbox testing environment running regression mock tracking suites.
