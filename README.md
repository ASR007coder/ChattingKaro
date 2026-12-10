# ChattingKaro 💬

**A real-time random stranger chat application.**

ChattingKaro is a web-based platform where users can connect with random strangers and communicate in real time. The project is being developed with a focus on backend engineering, session management, real-time communication, and scalable application architecture.

> 🚧 **Project Status:** Under Active Development

---

## ✨ Planned Features

- Random stranger matching.
- Real-time messaging.
- Visitor session management.
- Secure session authentication.
- Redis-powered visitor status management.
- Chat room management.
- End chat and find another stranger.
- User reporting system.
- Basic abuse prevention and security.

## 🛠️ Tech Stack

| Technology            | Purpose                                |
| --------------------- | -------------------------------------- |
| Python                | Backend programming                    |
| FastAPI               | Backend API framework                  |
| Redis                 | Session storage and visitor management |
| SQLite / PostgreSQL   | Persistent database (planned)          |
| HTML, CSS, JavaScript | Frontend (planned)                     |
| WebSocket             | Real-time communication (planned)      |
| Docker                | Running Redis locally                  |

## 📁 Project Structure

```text
chattingKaro/
│
├── backend/
│   ├── app/
│   │   └── routers/
│   │       └── health.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── redis.py
│   │
│   ├── tests/
│   │   └── test_redis.py
│   │
│   └── main.py
│
├── frontend/
│
├── database/
│
├── .env
├── .gitignore
└── README.md
```

*The structure will evolve as development progresses.*

## ⚙️ Getting Started

Follow these instructions to run the backend locally.

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd chattingKaro
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install fastapi uvicorn redis pydantic-settings
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
REDIS_URL=redis://localhost:6379/0
```

**Important:** Never commit your actual `.env` file or private credentials to GitHub.

### 5. Start Redis using Docker

```powershell
docker run --name chattingkaro-redis -p 6379:6379 -d redis:7-alpine
```

If the container already exists, start it using:

```powershell
docker start chattingkaro-redis
```

Verify Redis:

```powershell
docker exec chattingkaro-redis redis-cli ping
```

Expected output:

```text
PONG
```

### 6. Run the Redis connection test

From the project root:

```powershell
python -m backend.tests.test_redis
```

### 7. Start the FastAPI server

```powershell
uvicorn backend.main:app --reload
```

The backend should now be running at:

```text
http://127.0.0.1:8000
```

## 🩺 Health Check API

The backend provides a health-check endpoint to verify application and Redis availability.

**Endpoint:**

```http
GET /health
```

**Successful response:**

```json
{
  "status": "healthy",
  "message": "ChattingKaro API is working",
  "redis": "connected"
}
```

If Redis is unavailable, the endpoint returns HTTP `503 Service Unavailable`.

## 🏗️ Architecture Overview

The backend follows a modular structure:

- **main.py:** Application entry point and FastAPI configuration.
- **core/config.py:** Centralized environment configuration.
- **core/redis.py:** Redis client creation and configuration.
- **app/routers/:** API route organization.
- **tests/:** Backend testing.

Redis is initialized during FastAPI application startup and closed during shutdown using the application lifespan.

##

## 🔒 Security Considerations

Security is an important part of the development process.

Planned considerations include:

- Secure session token generation.
- Server-side session validation.
- Input validation.
- CAPTCHA verification.
- Rate limiting.
- Unauthorized access prevention.
- User reporting and abuse prevention.

## 🎯 Project Goal

The goal of ChattingKaro is to build a functional random stranger chat application while developing a strong understanding of professional backend engineering concepts, including API design, asynchronous programming, Redis, WebSockets, session management, and system reliability.

---

**Built with Python and FastAPI.** ❤️
