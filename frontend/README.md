# 📱 Todo Mobile App - React Native Frontend

> A modern, production-ready React Native todo application with JWT authentication, real-time statistics, and seamless API integration.

![React Native](https://img.shields.io/badge/React_Native-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![Expo](https://img.shields.io/badge/Expo-000020?style=flat-square&logo=expo&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)

---

## 📸 Screenshots

<table>
  <tr>
    <td><img src="screenshots/login.jpg" width="200"/></td>
    <td><img src="screenshots/signup.jpg" width="200"/></td>
    <td><img src="screenshots/dashboard.jpg" width="200"/></td>
    <td><img src="screenshots/profile.jpg" width="200"/></td>
  </tr>
  <tr>
    <td align="center"><b>Login</b></td>
    <td align="center"><b>Signup</b></td>
    <td align="center"><b>Dashboard</b></td>
    <td align="center"><b>Profile</b></td>
  </tr>
</table>

---

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph "Mobile App - React Native"
        A[Login/Signup Screen]
        B[Dashboard Screen]
        C[Profile Screen]
        D[AuthContext]
        E[API Service]
        F[AsyncStorage]
    end
    
    subgraph "Backend - FastAPI"
        G[API Routes]
        H[Authentication]
        I[JWT Middleware]
        J[Database Service]
    end
    
    subgraph "Database"
        K[(MongoDB)]
        L[Users Collection]
        M[Todos Collection]
    end
    
    A -->|Login/Signup| D
    B -->|CRUD Operations| E
    C -->|Update Profile| E
    D -->|Store Token| F
    D -->|API Calls| E
    E -->|HTTP Requests| G
    G -->|Validate Token| I
    I -->|Verify JWT| H
    G -->|Query Data| J
    J -->|Read/Write| K
    K --> L
    K --> M
    
    style A fill:#6366f1,color:#fff
    style B fill:#6366f1,color:#fff
    style C fill:#6366f1,color:#fff
    style G fill:#10b981,color:#fff
    style K fill:#f59e0b,color:#fff
```

---

## 🔐 Authentication Flow

```mermaid
sequenceDiagram
    participant User
    participant Mobile App
    participant FastAPI
    participant MongoDB
    participant JWT
    
    User->>Mobile App: Enter Credentials
    Mobile App->>FastAPI: POST /auth/login
    FastAPI->>MongoDB: Verify User
    MongoDB-->>FastAPI: User Data
    FastAPI->>JWT: Generate Token
    JWT-->>FastAPI: Access Token
    FastAPI-->>Mobile App: Token + User Data
    Mobile App->>Mobile App: Store in AsyncStorage
    Mobile App-->>User: Navigate to Dashboard
    
    Note over Mobile App,FastAPI: All subsequent requests include JWT token
    
    Mobile App->>FastAPI: GET /todos (with token)
    FastAPI->>JWT: Verify Token
    JWT-->>FastAPI: Valid ✓
    FastAPI->>MongoDB: Fetch User Todos
    MongoDB-->>FastAPI: Todos Data
    FastAPI-->>Mobile App: Return Todos
```

---

## ✨ Features Implemented

### Authentication
- ✅ JWT-based login/signup with validation
- ✅ Auto-login on app restart
- ✅ Secure token storage with AsyncStorage
- ✅ Password validation (minimum 6 characters)

### Dashboard
- ✅ Real-time statistics (Total, Completed, Pending)
- ✅ Create, update, delete todos via API
- ✅ Mark todos as complete/incomplete
- ✅ Filter by status (All, Pending, Completed)
- ✅ Pull-to-refresh functionality
- ✅ Empty state handling

### Profile
- ✅ View user details
- ✅ Edit profile (name, email)
- ✅ Logout functionality
- ✅ Account deletion

### UI/UX
- ✅ Modern, clean design with smooth animations
- ✅ Loading states and error handling
- ✅ Bottom tab navigation
- ✅ Modal dialogs
- ✅ Responsive design

---

## 🛠 Tech Stack

```
Frontend:        React Native (Expo)
Navigation:      React Navigation v7
State:           Context API + Hooks
API Client:      Axios
Storage:         AsyncStorage
UI:              Expo Vector Icons
```

---

## 🚀 Installation & Setup

### Prerequisites
- Node.js 14+
- npm or yarn
- Expo Go app on your phone ([iOS](https://apps.apple.com/app/expo-go/id982107779) | [Android](https://play.google.com/store/apps/details?id=host.exp.exponent))

### Steps

```bash
# 1. Clone repository
git clone <repo-url>
cd todo-mobile-app

# 2. Install dependencies
npm install

# 3. Configure API URL
# Edit src/config/api.js and add your computer's IP
export const API_CONFIG = {
  BASE_URL: 'http://YOUR_IP_ADDRESS:8000',  // e.g., http://192.168.1.100:8000
};

# 4. Start the app
npm start

# 5. Scan QR code with Expo Go
```

**Find Your IP:**
- Mac/Linux: `ifconfig | grep "inet "`
- Windows: `ipconfig`

> ⚠️ Make sure your phone and computer are on the same WiFi network!

---

## 📂 Project Structure

```
frontend/
├── src/
│   ├── config/
│   │   └── api.js              # API configuration
│   ├── context/
│   │   └── AuthContext.js      # Auth state management
│   ├── navigation/
│   │   └── AppNavigator.js     # Navigation setup
│   ├── screens/
│   │   ├── LoginScreen.js      # Login UI
│   │   ├── SignupScreen.js     # Signup UI
│   │   ├── DashboardScreen.js  # Todo list & stats
│   │   └── ProfileScreen.js    # User profile
│   └── services/
│       └── api.js              # API client
├── assets/                     # App icons
├── App.js                      # Root component
└── package.json
```

---

## 🔌 API Integration

All API endpoints integrated:

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/v1/auth/signup` | POST | User registration |
| `/api/v1/auth/login` | POST | User login |
| `/api/v1/users/me` | GET | Get profile |
| `/api/v1/users/me` | PUT | Update profile |
| `/api/v1/todos` | GET | Fetch todos |
| `/api/v1/todos` | POST | Create todo |
| `/api/v1/todos/:id` | PUT | Update todo |
| `/api/v1/todos/:id` | DELETE | Delete todo |
| `/api/v1/todos/stats/summary` | GET | Get statistics |

### API Client Features:
- Automatic JWT token injection in headers
- Request/response interceptors for error handling
- 401 handling with auto-logout
- Timeout configuration

---

## 📊 Data Flow

```mermaid
graph LR
    A[User Action] --> B[React Component]
    B --> C[useState/Context]
    C --> D{API Call?}
    D -->|Yes| E[Axios Service]
    D -->|No| F[Update UI]
    E --> G[Add JWT Token]
    G --> H[HTTP Request]
    H --> I[FastAPI Endpoint]
    I --> J[Validate Token]
    J --> K{Valid?}
    K -->|No| L[401 Error]
    K -->|Yes| M[Process Request]
    M --> N[MongoDB Query]
    N --> O[Return Data]
    O --> P[JSON Response]
    P --> E
    E --> C
    C --> F
    L --> C
    
    style A fill:#6366f1,color:#fff
    style I fill:#10b981,color:#fff
    style N fill:#f59e0b,color:#fff
```

---

## 🧪 Testing Guide

1. **Signup**: Enter name, email, password → Auto-login
2. **Create Todo**: Tap + button → Add title & description
3. **Complete Todo**: Tap on todo → Checkmark appears
4. **Filter**: Tap "Completed" → See only completed todos
5. **Delete**: Tap trash icon → Confirm deletion
6. **Profile**: Edit name → Changes reflected immediately
7. **Logout & Login**: Data persists across sessions

---

## 🐛 Troubleshooting

**Network Request Failed:**
```bash
# Check backend is running
cd backend && python run.py

# Verify API URL in src/config/api.js
# Ensure same WiFi network
```

**White Screen:**
```bash
# Clear cache and restart
npx expo start -c
```

**Module Not Found:**
```bash
# Reinstall dependencies
rm -rf node_modules
npm install
```

---

## 📦 Dependencies

```json
{
  "expo": "~54.0.0",
  "react": "18.3.1",
  "react-native": "0.76.5",
  "@react-navigation/native": "^7.0.0",
  "@react-navigation/native-stack": "^7.0.0",
  "@react-navigation/bottom-tabs": "^7.0.0",
  "axios": "^1.6.5",
  "@react-native-async-storage/async-storage": "~2.1.0",
  "@expo/vector-icons": "^14.0.0"
}
```
## 🔒 Security Features

- JWT token-based authentication
- Secure password validation
- Token storage in AsyncStorage (encrypted)
- Automatic token expiry handling
- Input validation on all forms
- HTTPS ready for production
---

## 📧 Links

**Backend Repository:** [Link to backend repo]  
**Live Demo:** [If deployed]

---