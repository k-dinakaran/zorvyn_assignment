# Finance Dashboard Backend API

## Overview

This project is a **Finance Dashboard Backend API** built as part of a backend developer assignment.
The system allows users to manage financial records, view analytics, and enforce role-based access control.

The backend supports:

* User Management
* Financial Records Management
* Dashboard Analytics
* Role-Based Access Control
* Authentication & Authorization
* Pagination & Filtering

---

# Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* JWT Authentication
* Pydantic
* Python 3.10+

---

# Features

## Authentication

* User login
* Admin-only user registration
* JWT token authentication

### Endpoints

* `POST /auth/login`
* `POST /auth/register`

---

## Users Management (Admin Only)

* Create users
* Update users
* Delete users
* Activate / Deactivate users
* Pagination
* Search & Filtering

### Endpoints

* `GET /users`
* `GET /users/{id}`
* `POST /users`
* `PUT /users/{id}`
* `DELETE /users/{id}`
* `PATCH /users/{id}/status`

---

## Financial Records

* Create records
* View records
* Update records
* Delete records
* Pagination
* Filtering

### Endpoints

* `POST /records`
* `GET /records`
* `GET /records/{id}`
* `PUT /records/{id}`
* `DELETE /records/{id}`

---

## Dashboard Analytics

The dashboard provides financial insights based on **user roles** and **filters**.

### Endpoints

* `GET /dashboard/summary`
* `GET /dashboard/category-wise`
* `GET /dashboard/recent`
* `GET /dashboard/monthly`

---

## Dashboard Logic

### Role-Based Behavior

#### Admin

Admin can view:

* All users data
* Filter by role (analyst, viewer, admin)
* Filter by specific user ID
* View overall financial summary

Examples:

```
GET /dashboard/summary
GET /dashboard/summary?role=analyst
GET /dashboard/summary?user_id=3
```

---

#### Analyst

Analyst can:

* View only their own financial records
* View personal dashboard analytics

Example:

```
GET /dashboard/summary
```

Returns only analyst's data.

---

#### Viewer

Viewer can:

* View only their own data
* Read-only access

---

## Dashboard Summary

Returns:

* Total Income
* Total Expense
* Net Balance

Example Response:

```json
{
  "total_income": 50000,
  "total_expense": 20000,
  "net_balance": 30000
}
```

---

## Category-wise Analytics

Endpoint:

```
GET /dashboard/category-wise
```

Returns:

* Total grouped by category

Example:

```json
[
  {
    "category": "Food",
    "total": 5000
  },
  {
    "category": "Transport",
    "total": 3000
  }
]
```

---

## Recent Activities

Endpoint:

```
GET /dashboard/recent
```

Returns:

* Latest 5 financial records

Example:

```json
[
  {
    "amount": 500,
    "type": "expense",
    "category": "Food"
  }
]
```

---

## Monthly Trends

Endpoint:

```
GET /dashboard/monthly
```

Returns:

* Monthly income
* Monthly expenses

Example:

```json
[
  {
    "month": "Jan",
    "income": 10000,
    "expense": 5000
  }
]
```

---

## Health Check

### Endpoint

* `GET /health`

Response:

```json
{
  "status": "ok",
  "service": "finance-dashboard",
  "version": "0.1.0"
}
```

---

# Role-Based Access

### Admin

* Full access
* Manage users
* Manage records
* View analytics

### Analyst

* Create records
* Update own records
* View dashboard

### Viewer

* View records
* View dashboard

---

# Pagination

Supported endpoints:

* `GET /users`
* `GET /records`

Example:

```
GET /records?page=1&limit=10
```

---

# Filtering

### Users

```
GET /users?role=analyst
GET /users?status=active
GET /users?search=rahul
```

### Records

```
GET /records?type=income
GET /records?category=Food
GET /records?start_date=2024-01-01
GET /records?end_date=2024-12-31
```

---

# Authentication Flow

This API uses **JWT Authentication**. Follow the steps below to access protected endpoints.

## Step 1: Login

Call the login endpoint:

```
POST /auth/login
```

Request Body:

```json
{
  "email": "user@test.com",
  "password": "password"
}
```

---

## Step 2: Generate Access Token

If login is successful, the API returns:

```json
{
  "access_token": "your_access_token_here",
  "token_type": "bearer"
}
```

---

## Step 3: Copy Access Token

Copy the `access_token` from the response.

---

## Step 4: Authorize in Swagger

1. Open Swagger UI
2. Click **Authorize 🔒**
3. Paste token:

```
Bearer your_access_token_here
```

4. Click **Authorize**

---

## Step 5: Call Protected APIs

Now you can access protected endpoints:

* `/users`
* `/records`
* `/dashboard`

---

## Authentication Flow

```
Login
↓
Generate Access Token
↓
Copy Access Token
↓
Paste in Authorization
↓
Call Protected APIs
```


# Database Schema

## Users Table

* id
* name
* email
* password
* role
* status
* created_at

## Financial Records Table

* id
* amount
* type
* category
* date
* notes
* user_id
* created_at

---

# Setup Instructions

## Clone Repository

```
git clone https://github.com/k-dinakaran/Finance-Dashboard-Backend-API.git
cd zorvyn_assignment
```

## Create Virtual Environment

```
python -m venv venv
```

Activate:

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

---

## Install Dependencies

```
pip install -r requirements.txt
```

---

## Environment Variables

Create `.env` file:

```
DATABASE_URL=your_database_url_here
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## Run Server

```
uvicorn app.main:app --reload
```

---

# API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

OpenAPI:

```
http://127.0.0.1:8000/openapi.json
```

---

# Project Structure

```text
app/
 ├── main.py
 ├── config.py
 ├── database.py
 │
 ├── routers/
 ├── models/
 ├── schemas/
 ├── services/
 ├── dependencies/
 ├── utils/
```

---

# Assumptions

* Admin manages users
* Analyst manages own records
* Viewer has read-only access
* Soft delete for users

---

# Future Improvements

* Unit tests
* Rate limiting
* Caching
* Docker support
* Logging

---

# Author

K.Dinakaran
