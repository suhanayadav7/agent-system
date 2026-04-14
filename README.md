# 🚀 Agent System (FastAPI)

A simple and scalable backend system built using FastAPI to manage agents and handle API-based interactions efficiently. This project demonstrates clean API design, request handling, and backend fundamentals.

---

## 📌 Features

* Create and manage agents
* RESTful API endpoints
* Interactive API documentation with Swagger UI
* Lightweight and fast backend using FastAPI

---

## 🛠️ Tech Stack

* Python
* FastAPI
* Uvicorn

---

## ▶️ Getting Started

### 1. Clone the repository

```
git clone https://github.com/suhanayadav7/agent-system.git
cd agent-system
```

### 2. Install dependencies

```
pip install fastapi uvicorn
```

### 3. Run the server

```
uvicorn main:app --reload
```

### 4. Open API docs

```
http://127.0.0.1:8000/docs
```

---

## 📂 Project Structure

```
agent-system/
│── main.py
│── README.md
```

---

## 📌 API Overview

* `GET /` → Home route
* `GET /agents` → Fetch all agents
* `POST /agents` → Create a new agent
* `GET /usage-summary` → Get usage data

---

##  Design Considerations

### 1. How would you extend this system to support billing without double charging?

To prevent double charging, I would implement an idempotent billing mechanism where each transaction has a unique identifier. Before processing any payment, the system checks if the transaction ID already exists. If it does, the request is ignored to avoid duplicate charges. Billing data would be stored with clear statuses (pending, success, failed), and database transactions would ensure consistency. Retry logic would also be handled carefully so that repeated requests do not result in multiple charges.

---

### 2. How would you store this data if scale increases (100K agents)?

As the system scales, I would shift from in-memory storage to a production-grade database like PostgreSQL or MongoDB. Proper indexing (e.g., on agent IDs) would ensure fast data retrieval. I would also use caching (like Redis) for frequently accessed data and implement pagination to handle large datasets efficiently. For further scalability, the system could be broken into microservices and deployed behind a load balancer to handle high traffic smoothly.

---

## ‍ Author

Suhana

---

## ⭐ Final Note

This project is built to demonstrate backend development skills using FastAPI, focusing on scalability, clean design, and real-world system thinking.

