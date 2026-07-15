# Multi-Container Application Deployment using Docker Compose 🚀

## 📌 Project Overview

This project demonstrates a multi-container application deployment using Docker Compose.

The application consists of:
- Flask Web Application
- MySQL Database

Both services run in separate Docker containers and communicate through Docker networking.

## 🏗️ Architecture

```
User Browser
      |
      |
Flask Application Container
      |
      |
MySQL Database Container
```

## 🛠 Technologies Used

- Docker
- Docker Compose
- Python Flask
- MySQL
- Container Networking
- Linux Fundamentals

## 📂 Project Structure

```
docker-compose-application
│
├── app
│   ├── app.py
│   └── requirements.txt
│
├── database
│
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## ⚙️ How to Run the Project

### Build and Start Containers

```bash
docker compose up --build
```

### Stop Containers

```bash
docker compose down
```

## 🌐 Access Application

Application:

```
http://localhost:5000
```

Database Connection Test:

```
http://localhost:5000/db
```

## 📸 Application Screenshots

(Add screenshots here)

## 📚 Learning Outcomes

- Learned multi-container application deployment.
- Configured Flask and MySQL services using Docker Compose.
- Implemented container networking and volume management.
- Managed application lifecycle using Docker Compose.

## 👩‍💻 Author

Shereen Hasnain