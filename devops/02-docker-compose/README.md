# 🐳 Project 02: Docker Compose

## What is Docker Compose?

**In simple terms:** Docker Compose lets you run multiple containers together with one command. Real apps often need multiple services (web app + database + cache).

**Problem it solves:** Instead of running `docker run` for each container, you define everything in one file.

---

## 🎯 What You'll Build

A complete web application with:
- **Frontend:** Simple web page
- **Backend API:** Python Flask
- **Database:** PostgreSQL

All running together with one command!

---

## 📁 Project Files

```
02-docker-compose/
├── docker-compose.yml  # Defines all our services
├── backend/
│   ├── app.py          # Python API
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   └── index.html      # Simple web page
└── README.md
```

---

## 🚀 Step-by-Step Guide

### Step 1: Understand docker-compose.yml

```yaml
# This file defines all services that make up our app
version: '3.8'

services:
  # Service 1: Our backend API
  backend:
    build: ./backend
    ports:
      - "5000:5000"
    depends_on:
      - db
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/myapp

  # Service 2: PostgreSQL database
  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=myapp

  # Service 3: Frontend web server
  frontend:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./frontend:/usr/share/nginx/html
```

### Step 2: Run Everything

```bash
# Start all services (from the project folder)
docker compose up

# Or run in background (detached mode)
docker compose up -d
```

### Step 3: Test It!

- **Frontend:** http://localhost:8080
- **Backend API:** http://localhost:5000
- **API Health:** http://localhost:5000/health

### Step 4: Stop Everything

```bash
# Stop and remove containers
docker compose down

# Also remove volumes (database data)
docker compose down -v
```

---

## 🔧 Useful Docker Compose Commands

```bash
# Start services
docker compose up

# Start in background
docker compose up -d

# View logs
docker compose logs

# View logs for specific service
docker compose logs backend

# Stop services
docker compose down

# Rebuild and start
docker compose up --build

# List running services
docker compose ps
```

---

## ✅ Success Checklist

- [ ] All 3 services start without errors
- [ ] Frontend shows at http://localhost:8080
- [ ] Backend API responds at http://localhost:5000
- [ ] Services can communicate with each other

---

## 🎓 What You Learned

1. **docker-compose.yml** - Define multiple services in one file
2. **depends_on** - Control startup order
3. **volumes** - Share files between host and container
4. **environment** - Set environment variables
5. **networks** - Containers can talk to each other by service name

---

## 🔜 Next Steps

Move on to **Project 03: GitHub Actions CI/CD** to automate building and testing!
