# 🚀 Todo API - FastAPI Backend

A production-ready REST API with JWT authentication, MongoDB database, and comprehensive todo management.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

---

## 🏗️ Backend Architecture

```mermaid
graph TB
    A[FastAPI Main App] --> B[CORS Middleware]
    B --> C[Auth Router]
    B --> D[Users Router]
    B --> E[Todos Router]
    
    C --> F[Signup Handler]
    C --> G[Login Handler]
    
    D --> H[Get Profile]
    D --> I[Update Profile]
    
    E --> J[Get Todos]
    E --> K[Create Todo]
    E --> L[Update Todo]
    E --> M[Delete Todo]
    
    F --> N[Security Utils]
    G --> N
    H --> O[Dependencies]
    I --> O
    J --> O
    K --> O
    L --> O
    M --> O
    
    N --> P[Password Hashing]
    N --> Q[JWT Token Gen]
    
    O --> R[Get Current User]
    R --> S[Verify JWT]
    
    J --> T[(MongoDB)]
    K --> T
    L --> T
    M --> T
    F --> T
    G --> T
    H --> T
    I --> T
    
    style A fill:#6366f1,color:#fff
    style N fill:#10b981,color:#fff
    style T fill:#f59e0b,color:#fff
```

---

## 🔐 Authentication Process

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant JWT
    participant DB
    
    rect rgb(200, 220, 250)
    Note over Client,DB: Registration Flow
    Client->>API: POST /auth/signup
    API->>API: Hash Password (Bcrypt)
    API->>DB: Create User
    DB-->>API: User Created
    API->>JWT: Generate Token
    JWT-->>API: Access Token
    API-->>Client: Token + User Data
    end
    
    rect rgb(220, 250, 200)
    Note over Client,DB: Login Flow
    Client->>API: POST /auth/login
    API->>DB: Find User by Email
    DB-->>API: User Data
    API->>API: Verify Password
    API->>JWT: Generate Token
    JWT-->>API: Access Token
    API-->>Client: Token + User Data
    end
    
    rect rgb(250, 220, 200)
    Note over Client,DB: Protected Request
    Client->>API: GET /todos (with Bearer Token)
    API->>JWT: Decode & Verify Token
    JWT-->>API: User Email
    API->>DB: Find User
    DB-->>API: User Details
    API->>DB: Fetch User's Todos
    DB-->>API: Todos Data
    API-->>Client: Return Todos
    end
```

---

## ⚡ Quick Start

```bash
# 1. Clone & Navigate
git clone <repo-url>
cd backend

# 2. Create Virtual Environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install Dependencies
pip install -r requirements.txt

# 4. Setup Environment
cp .env.example .env
# Edit .env with your MongoDB URL and generate SECRET_KEY

# 5. Run Server
python run.py
```

Server runs at: **http://localhost:8000**

API Docs: **http://localhost:8000/docs**

---

## 🔧 Environment Setup

Create `.env` file:

```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=todo_app
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=43200
```

**Generate SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

## 📁 Project Structure

```
backend/
├── app/
│   ├── models/
│   │   ├── user.py         # User model
│   │   └── todo.py         # Todo model
│   ├── schemas/
│   │   ├── user.py         # User schemas (Pydantic)
│   │   └── todo.py         # Todo schemas
│   ├── routers/
│   │   ├── auth.py         # Auth endpoints
│   │   ├── users.py        # User endpoints
│   │   └── todos.py        # Todo endpoints
│   ├── utils/
│   │   ├── security.py     # JWT & password hashing
│   │   └── dependencies.py # Auth dependencies
│   ├── config.py           # Configuration
│   ├── database.py         # MongoDB connection
│   └── main.py             # FastAPI app
├── .env                    # Environment variables
├── requirements.txt        # Dependencies
├── run.py                 # Entry point
└── README.md
```

---

## 📊 Database Schema

```mermaid
erDiagram
    USERS ||--o{ TODOS : owns
    USERS {
        ObjectId _id PK
        string email UK
        string full_name
        string hashed_password
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    TODOS {
        ObjectId _id PK
        string title
        string description
        boolean completed
        string user_id FK
        datetime created_at
        datetime updated_at
    }
```

---

## 🔌 API Endpoints

### **Authentication**

#### 1. Signup
```bash
curl -X POST "http://localhost:8000/api/v1/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123",
    "full_name": "John Doe"
  }'
```

**Response:**
```json
{
  "message": "User created successfully",
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "user": {
    "_id": "507f1f77bcf86cd799439011",
    "email": "user@example.com",
    "full_name": "John Doe"
  }
}
```

#### 2. Login
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

---

### **User Profile**

#### 3. Get Profile
```bash
curl -X GET "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

#### 4. Update Profile
```bash
curl -X PUT "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Jane Doe"
  }'
```

---

### **Todos**

#### 5. Create Todo
```bash
curl -X POST "http://localhost:8000/api/v1/todos" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false
  }'
```

#### 6. Get All Todos
```bash
# Get all todos
curl -X GET "http://localhost:8000/api/v1/todos" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# Filter completed todos
curl -X GET "http://localhost:8000/api/v1/todos?completed=true" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# With pagination
curl -X GET "http://localhost:8000/api/v1/todos?skip=0&limit=10" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

#### 7. Update Todo
```bash
curl -X PUT "http://localhost:8000/api/v1/todos/507f1f77bcf86cd799439012" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true
  }'
```

#### 8. Delete Todo
```bash
curl -X DELETE "http://localhost:8000/api/v1/todos/507f1f77bcf86cd799439012" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

#### 9. Get Statistics
```bash
curl -X GET "http://localhost:8000/api/v1/todos/stats/summary" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Response:**
```json
{
  "total": 10,
  "completed": 7,
  "pending": 3,
  "completion_rate": 70.0
}
```

---

## 🛠 Tech Stack

- **Framework:** FastAPI 0.109.0
- **Database:** MongoDB (Motor async driver)
- **Authentication:** JWT (python-jose)
- **Password Hashing:** Bcrypt (passlib)
- **Validation:** Pydantic
- **Server:** Uvicorn

---

## ✨ Features

✅ JWT-based authentication  
✅ Secure password hashing (Bcrypt)  
✅ MongoDB async operations  
✅ Input validation with Pydantic  
✅ CORS enabled for frontend  
✅ Auto-generated API docs (Swagger)  
✅ Error handling with proper status codes  
✅ RESTful API design  
✅ User-specific data isolation  
✅ Statistics endpoint  

---

## 🔒 Security Implementation

```mermaid
graph LR
    A[User Password] -->|Hash| B[Bcrypt]
    B -->|Store| C[(Database)]
    D[Login Request] -->|Verify| B
    B -->|Match| E[Generate JWT]
    E -->|Sign| F[SECRET_KEY]
    F -->|Return| G[Access Token]
    G -->|Use in| H[Protected Routes]
    H -->|Validate| I[JWT Middleware]
    I -->|Decode| F
    F -->|Extract| J[User Identity]
    
    style B fill:#10b981,color:#fff
    style E fill:#6366f1,color:#fff
    style I fill:#f59e0b,color:#000
```

### Security Features:
- Passwords hashed with Bcrypt (salt rounds)
- JWT tokens with 30-day expiry
- Request validation with Pydantic
- CORS configuration
- Environment-based secrets
- User data isolation (users only see their own todos)

---

## 📝 API Summary

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/auth/signup` | POST | ❌ | Register user |
| `/api/v1/auth/login` | POST | ❌ | Login user |
| `/api/v1/users/me` | GET | ✅ | Get profile |
| `/api/v1/users/me` | PUT | ✅ | Update profile |
| `/api/v1/users/me` | DELETE | ✅ | Delete account |
| `/api/v1/todos` | GET | ✅ | List todos |
| `/api/v1/todos` | POST | ✅ | Create todo |
| `/api/v1/todos/:id` | GET | ✅ | Get todo |
| `/api/v1/todos/:id` | PUT | ✅ | Update todo |
| `/api/v1/todos/:id` | DELETE | ✅ | Delete todo |
| `/api/v1/todos/stats/summary` | GET | ✅ | Get stats |

---

## 🧪 Testing

Visit **http://localhost:8000/docs** for interactive API testing with Swagger UI.

### Quick Test Sequence:
```bash
# 1. Signup
curl -X POST http://localhost:8000/api/v1/auth/signup ...

# 2. Copy the access_token from response

# 3. Create todo
curl -X POST http://localhost:8000/api/v1/todos \
  -H "Authorization: Bearer YOUR_TOKEN" ...

# 4. Get todos
curl -X GET http://localhost:8000/api/v1/todos \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## 📦 Dependencies

```txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
motor==3.3.2
pydantic==2.5.3
pydantic-settings==2.1.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-dotenv==1.0.0
```

## 📧 Links
**Frontend Repository:** [Link to frontend repo]  
**API Documentation:** http://localhost:8000/docs

---