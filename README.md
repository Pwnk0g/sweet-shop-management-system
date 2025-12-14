🍬 Sweet Shop Management System

A full-stack Sweet Shop Management System built using FastAPI (Backend) and React (Frontend).
The application allows users to register, log in, view sweets, purchase items, and manage inventory with role-based access.

🚀 Features
👤 Authentication

User registration

User login

JWT-based authentication

🍩 Sweet Management

Add new sweets

View all available sweets

Search sweets by name

Update sweet details

Delete sweets (Admin only)

📦 Inventory Management

Purchase sweets (quantity decreases)

Restock sweets (Admin only)

Purchase button disabled when stock is zero

🧪 Testing

Backend unit tests using Pytest

Test-driven development approach

🛠️ Tech Stack
Backend

Python

FastAPI

SQLAlchemy

SQLite

JWT Authentication

Pytest

Frontend

React

Vite

Axios

Tools

Git & GitHub

Swagger UI (API documentation)

📁 Project Structure
sweet-shop/
│
├── backend/
│   ├── requirements.txt
│   └── app/
│       ├── main.py
│       ├── database.py
│       ├── models.py
│       ├── schemas.py
│       ├── auth.py
│       ├── deps.py
│       ├── routers/
│       │   ├── auth.py
│       │   └── sweets.py
│       └── tests/
│           ├── test_auth.py
│           └── test_sweets.py
│
├── frontend/
│   ├── src/
│   │   ├── api.js
│   │   ├── App.jsx
│   │   ├── Sweets.jsx
│   │   └── main.jsx
│   ├── index.html
│   └── package.json
│
└── README.md

⚙️ Setup Instructions
✅ Prerequisites

Python 3.9+

Node.js 18+

Git

🔧 Backend Setup
Step 1: Navigate to backend
cd backend

Step 2: Install dependencies
pip install -r requirements.txt

Step 3: Run the server
uvicorn app.main:app --reload

Step 4: Open API docs

👉 http://127.0.0.1:8000/docs

🎨 Frontend Setup
Step 1: Navigate to frontend
cd frontend

Step 2: Install dependencies
npm install

Step 3: Run frontend
npm run dev

Step 4: Open app

👉 http://localhost:5173

🧪 Running Tests

From the backend directory:

pytest


You should see all tests passing ✅

🔐 API Endpoints
Auth

POST /api/auth/register

POST /api/auth/login

Sweets

GET /api/sweets

POST /api/sweets

GET /api/sweets/search

PUT /api/sweets/{id}

DELETE /api/sweets/{id} (Admin)

Inventory

POST /api/sweets/{id}/purchase

POST /api/sweets/{id}/restock (Admin)

🤖 My AI Usage

I used ChatGPT as an AI assistant during development to:

Generate initial backend and frontend boilerplate

Design REST API structure

Write unit tests using Pytest

Debug FastAPI import and configuration issues

Improve code structure and best practices

Draft this README documentation

All AI-generated code was reviewed, understood, and modified manually to ensure correctness, maintainability, and adherence to project requirements.

Reflection

AI significantly improved development speed and helped resolve issues faster, but all architectural decisions and final implementations were made by me. AI acted as a productivity and learning tool, not a replacement for understanding.