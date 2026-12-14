# 🎟️ Flash-Sale Ticket & Order Tracker

### Real-Time Ticket Booking | Event-Driven Backend | Python Backend Engineering

A backend-focused ticket booking and order tracking system built using **Python, FastAPI, Redis, Apache Kafka, PostgreSQL, and Docker**.

The project demonstrates how modern backend technologies work together to handle high-demand ticket reservations, maintain live seat availability, prevent overselling, and process booking orders asynchronously.

---

## 🚀 Project Overview

Imagine thousands of users trying to book concert tickets at the same time. Processing every booking directly through a database can create performance bottlenecks.

This project solves that problem using an event-driven architecture.

- **FastAPI** handles incoming ticket booking requests.
- **Redis** manages real-time seat availability and caching.
- **Apache Kafka** handles asynchronous booking events.
- **Python Consumer Worker** processes booking messages in the background.
- **PostgreSQL** stores permanent booking and order records.
- **Docker** runs the application and supporting services together.

The goal is to build a beginner-friendly backend system while understanding real-world concepts such as caching, asynchronous processing, message queues, and distributed system architecture.

## ✨ Key Features

- **Real-Time Seat Reservation:** Manage available ticket inventory using Redis.
- **Overselling Prevention:** Prevent bookings from exceeding the available seat count.
- **Fast API Responses:** Return booking acceptance without waiting for database persistence.
- **Redis Caching:** Improve event availability checks using cached responses.
- **Event-Driven Processing:** Publish booking events to Apache Kafka.
- **Background Order Processing:** Consume Kafka messages using a Python worker.
- **PostgreSQL Persistence:** Store confirmed booking information permanently.
- **Docker Containerization:** Run the complete application infrastructure using Docker Compose.
- **API Documentation:** Explore and test endpoints through FastAPI Swagger UI.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Redis | Real-time seat inventory and caching |
| Apache Kafka | Event streaming and message processing |
| PostgreSQL | Relational database |
| psycopg2 | PostgreSQL connectivity |
| aiokafka | Asynchronous Kafka producer and consumer |
| Pydantic | Request data validation |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Uvicorn | ASGI application server |

## 🏗️ System Architecture

The project follows an event-driven backend architecture where booking requests and database operations are handled separately.

```mermaid
flowchart LR
    User[User / Client] --> API[FastAPI Server]

    API --> Redis[(Redis: Seats & Cache)]
    API --> Kafka[Kafka: Booking Events]

    Kafka --> Worker[Python Consumer Worker]

    Worker --> DB[(PostgreSQL: Saved Orders)]
```

### Architecture Components

1. **FastAPI:** Receives booking requests and validates user input.
2. **Redis:** Maintains live seat counters and cached event status.
3. **Apache Kafka:** Transfers booking events for asynchronous processing.
4. **Consumer Worker:** Reads booking events and saves booking records.
5. **PostgreSQL:** Maintains permanent booking information.
6. **Docker Compose:** Runs the application services together.

## 🔄 Booking Workflow

```mermaid
sequenceDiagram
    actor User
    participant API as FastAPI
    participant Redis
    participant Kafka
    participant Worker
    participant DB as PostgreSQL

    User->>API: Submit booking request
    API->>Redis: Check and reserve seats

    alt Seats available
        Redis-->>API: Reservation successful
        API->>Kafka: Publish booking.created
        API-->>User: 202 Accepted
        Kafka->>Worker: Deliver booking event
        Worker->>DB: Save booking record
    else Sold out
        Redis-->>API: Insufficient seats
        API-->>User: Sold Out response
    end
```

## 📂 Project Structure

```text
flash-sale-tracker/
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── init.sql
├── main.py
└── worker.py
```

### File Description

| File | Responsibility |
|---|---|
| main.py | FastAPI application and Kafka producer |
| worker.py | Kafka consumer and background database operations |
| init.sql | PostgreSQL booking table initialization |
| requirements.txt | Python dependencies |
| Dockerfile | Python application container configuration |
| docker-compose.yml | Multi-service application setup |

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/events/{event_id}/seed` | Initialize event seat inventory |
| GET | `/events/{event_id}/status` | Retrieve live event availability |
| POST | `/bookings` | Submit a ticket booking request |
| GET | `/bookings/{booking_id}` | Retrieve booking details |

### Example Booking Request

```json
{
  "event_id": "concert-1",
  "buyer_name": "Alex",
  "seats": 2
}
```

### Example Booking Response

```json
{
  "booking_id": "generated-booking-id",
  "status": "CONFIRMED"
}
```

*The response fields shown are illustrative; check the actual API implementation for its exact response schema.*

## ⚡ Redis Caching Strategy

Redis is used for fast event availability checks.

- First request: Retrieves the live seat counter.
- Second request: Returns cached event status if the cache is still valid.
- Cache expiration: 5 seconds.

This reduces repeated reads and improves response performance.

## 📨 Kafka Event Processing

The application uses Apache Kafka to separate booking requests from permanent database operations.

**Producer:**
- Receives booking requests.
- Reserves seats through Redis.
- Publishes booking events to the `booking.created` topic.

**Consumer:**
- Listens to the Kafka topic.
- Reads booking event messages.
- Inserts booking information into PostgreSQL.

## 🗄️ Database Design

PostgreSQL maintains the permanent booking records.

### Bookings Table

| Column | Description |
|---|---|
| id | Primary key |
| booking_id | Unique booking identifier |
| event_id | Event identifier |
| buyer_name | Customer name |
| seats | Number of reserved seats |
| status | Booking status |
| created_at | Booking creation timestamp |

## 🐳 Installation & Setup

### Prerequisites

- Python 3.11+
- Docker Desktop
- Git
- Basic knowledge of Python and REST APIs

### Step 1: Clone the Repository

```bash
git clone https://github.com/gowripriya521/flash-sale-tracker.git
```

### Step 2: Navigate to the Project

```bash
cd flash-sale-tracker
```

### Step 3: Start the Application

```bash
docker compose up --build
```

Docker Compose starts:

- FastAPI application
- Redis
- Apache Kafka
- PostgreSQL
- Python Consumer Worker

### Step 4: Open Swagger Documentation

```text
http://localhost:8000/docs
```

Use Swagger UI to interact with the API endpoints.

## 🧪 Testing the Application

### 1. Initialize Event Seats

```http
POST /events/concert-1/seed?total_seats=10
```

### 2. Check Available Seats

```http
GET /events/concert-1/status
```

### 3. Create a Booking

```http
POST /bookings
```

Request body:

```json
{
  "event_id": "concert-1",
  "buyer_name": "Alex",
  "seats": 2
}
```

### 4. Verify Booking Persistence

Use the returned booking ID:

```http
GET /bookings/{booking_id}
```

### 5. Test Overselling Protection

Try booking more seats than are available. Redis should reject the booking and restore the seat counter.

## 🎯 Learning Outcomes

Through this project, I am developing practical knowledge of:

- Python backend development.
- REST API development using FastAPI.
- Redis caching and in-memory data management.
- Apache Kafka producers and consumers.
- Event-driven architecture.
- Asynchronous background processing.
- PostgreSQL database operations.
- Docker and multi-container application deployment.
- Real-time inventory management.
- Backend system design concepts.

## 👩‍💻 Developer

**Gaddam Gowri Priya**

Python Backend Development | FastAPI | SQL | Databases | AI & Backend Technologies

- GitHub: https://github.com/gowripriya521
- LinkedIn: https://www.linkedin.com/in/gaddamgowripriya/

---

⭐ If you find this project useful, consider giving the repository a star!

**Built as a hands-on Python Backend Engineering project to explore real-world event-driven systems and scalable ticket booking workflows.**
