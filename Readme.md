# ☕ Chai Menu API – Read-Only Menu Management System

## 📌 Project Overview

The **Chai Menu API** is a lightweight REST API built using FastAPI for Chai Point, Bengaluru.

The objective of this project is to provide a centralized, read-only menu API that allows kiosk displays and mobile applications to retrieve the latest menu information without directly accessing a database.

The application serves menu information through JSON responses and supports retrieving all menu items, filtering items by category, and fetching individual menu items using their unique IDs.

## 🎯 Problem Statement

Chai Point wants its kiosk displays and mobile applications to access the latest menu information efficiently.

Allowing every client application to directly interact with a database can increase complexity and create unnecessary dependencies.

To address this problem, this project introduces a FastAPI-based REST API that provides a simple and standardized way to access menu information.

## 💡 Project Objectives

- Build a read-only REST API using FastAPI.
- Provide menu information through JSON responses.
- Retrieve all available menu items.
- Filter menu items based on categories.
- Retrieve individual menu items using their IDs.
- Implement response validation using Pydantic models.
- Handle invalid requests and missing resources using HTTP exceptions.

## 🏗️ Architecture

The application follows a simple API-based architecture:

1. **Client Applications:** Kiosk displays and mobile applications send HTTP GET requests.
2. **FastAPI Server:** Receives requests and processes the required operations.
3. **In-Memory Menu Data:** Stores the menu information used by the application.
4. **Pydantic Response Models:** Validate and structure API responses.
5. **JSON Response:** Returns the requested menu information to the client.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Pydantic | Data validation and response models |
| Uvicorn | ASGI server |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
chai_menu_project/
│
├── main.py
├── data.py
├── models.py
├── requirements.txt
├── .gitignore
└── README.md
```

### File Description

- `main.py` – Contains the FastAPI application and API endpoints.
- `data.py` – Contains the in-memory menu data.
- `models.py` – Defines Pydantic response models.
- `requirements.txt` – Contains project dependencies.
- `.gitignore` – Specifies files and folders excluded from Git tracking.

## 🔗 API Endpoints

The application provides the following endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns the welcome message |
| GET | `/menu` | Retrieves all menu items |
| GET | `/menu?category=chai` | Retrieves menu items belonging to a category |
| GET | `/menu/{item_id}` | Retrieves an individual menu item |

### Example API Requests

**1. Welcome Endpoint**

```http
GET /
```

**2. Retrieve All Menu Items**

```http
GET /menu
```

**3. Filter Menu Items by Category**

```http
GET /menu?category=chai
```

**4. Retrieve a Specific Menu Item**

```http
GET /menu/1
```

## ⚙️ Installation and Execution

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd chai_menu_project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Start the FastAPI Server

```bash
uvicorn main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## 📖 API Documentation

FastAPI automatically generates interactive API documentation.

Once the application is running, visit:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

These interfaces allow users to explore and test the available API endpoints directly from their browsers.

## 🧠 Key Concepts Implemented

- FastAPI application creation and configuration.
- REST API endpoint development.
- HTTP GET methods.
- Path parameters and query parameters.
- Pydantic response models.
- JSON serialization.
- HTTP exception handling.
- In-memory data management.
- Running FastAPI applications using Uvicorn.

## 🚀 Future Enhancements

- Integrate a database such as PostgreSQL or MongoDB.
- Add an admin interface for menu management.
- Implement authentication and authorization.
- Add automated API testing using Pytest.
- Introduce caching for frequently requested menu information.

## 👨‍💻 Author

**Aman Abhishek**

This project was developed as a practical implementation of Python backend development and REST API concepts using FastAPI.