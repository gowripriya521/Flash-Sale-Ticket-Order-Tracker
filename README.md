# 🎟️ Flash-Sale Ticket & Order Tracker

### Real-Time Ticket Booking & Order Tracking System

A beginner-friendly backend project built using **Python, FastAPI, Redis, Apache Kafka, PostgreSQL, and Docker**. This project demonstrates real-time seat availability, fast ticket reservations, Redis caching, and asynchronous booking processing using an event-driven architecture.

---

## 📌 Project Overview

When thousands of users try to book tickets at the same time, a traditional application can become slow because the database receives too many requests.

The **Flash-Sale Ticket & Order Tracker** addresses this challenge by using:

- **FastAPI** to receive and validate booking requests.
- **Redis** to manage live seat availability and cache event status.
- **Apache Kafka** to transfer booking events asynchronously.
- **PostgreSQL** to permanently store booking records.
- **Docker** to run the application services together.

The main goal is to understand how backend technologies work together to handle high-volume booking requests.

---

## ✨ Key Features

- Real-time ticket availability tracking.
- Redis-based seat inventory management.
- Atomic seat reservation using Redis operations.
- Redis caching for faster event status responses.
- Automatic cache expiration after 5 seconds.
- Asynchronous booking processing using Apache Kafka.
- Background Kafka consumer worker.
- Permanent booking storage in PostgreSQL.
- Duplicate booking protection using a unique booking ID.
- Docker-based multi-container application setup.
- API testing through FastAPI Swagger UI.

---

## 🏗️ System Architecture

The application follows an event-driven backend architecture.

```mermaid
flowchart LR
    User["User / Client"]
    API["FastAPI Server"]
    Redis[("Redis: Seats & Cache")]
    Kafka["Kafka Topic: booking.created"]
    Worker["Python Consumer Worker"]
    DB[("PostgreSQL: Saved Bookings")]

    User --> API
    API <--> Redis
    API --> Kafka
    Kafka --> Worker
    Worker --> DB

    classDef user fill:#164e63,stroke:#22d3ee,color:#ecfeff
    classDef api fill:#1e3a8a,stroke:#60a5fa,color:#eff6ff
    classDef cache fill:#7c2d12,stroke:#fb923c,color:#fff7ed
    classDef messaging fill:#4c1d95,stroke:#c084fc,color:#faf5ff
    classDef database fill:#14532d,stroke:#4ade80,color:#f0fdf4

    class User user
    class API api
    class Redis cache
    class Kafka messaging
    class Worker api
    class DB database
```

### Component Responsibilities

| Technology | Responsibility |
|---|---|
| Python | Main programming language |
| FastAPI | Handles HTTP requests and API endpoints |
| Redis | Manages available seats and event status cache |
| Apache Kafka | Transfers booking events asynchronously |
| PostgreSQL | Stores permanent booking records |
| Docker | Runs the application services in containers |

---

## 🔄 Booking Workflow

The following sequence diagram explains how a booking request moves through the application.

```mermaid
sequenceDiagram
    actor User
    participant API as FastAPI
    participant Redis
    participant Kafka
    participant Worker as Consumer Worker
    participant DB as PostgreSQL

    User->>API: POST /bookings
    API->>Redis: Check and subtract seats

    alt Seats available
        Redis-->>API: Seats reserved
        API->>Kafka: Send booking.created event
        API-->>User: 202 Accepted
        Kafka->>Worker: Deliver booking event
        Worker->>DB: Insert confirmed booking
        DB-->>Worker: Booking saved
    else Insufficient seats
        Redis-->>API: Insufficient inventory
        API-->>User: 400 Sold Out
    end
```

### Booking Workflow Explanation

1. The user sends a booking request to the FastAPI application.
2. FastAPI receives the event ID, buyer name, and number of seats.
3. Redis checks and decreases the available seat count.
4. If the seat count becomes negative, the application restores the deducted seats and rejects the booking.
5. If seats are available, FastAPI sends a `booking.created` event to Kafka.
6. FastAPI returns an HTTP `202 Accepted` response.
7. The Kafka consumer worker receives the booking event.
8. The worker saves the booking information permanently in PostgreSQL.

---

## ⚡ Redis Cache & Event Availability Workflow

### Real-Time Event Status & Caching Strategy

Redis caching improves event availability checks by reducing repeated processing and returning cached responses when available.

```mermaid
flowchart TD

    A["GET /events/{event_id}/status"] --> B{"Event Status<br/>In Redis Cache?"}

    B -->|"Yes"| C["Return Cached Data<br/>⚡ Fast Response"]

    B -->|"No"| D["Read Live Seat Counter<br/>From Redis"]

    D --> E{"Event Exists?"}

    E -->|"No"| F["❌ HTTP 404<br/>Event Not Found"]

    E -->|"Yes"| G["Create Event Status Payload"]

    G --> H["Save Cache in Redis<br/>TTL: 5 Seconds"]

    H --> I["Return Live Availability"]

    classDef api fill:#082f49,stroke:#06b6d4,color:#ecfeff,stroke-width:2px;
    classDef cache fill:#7c2d12,stroke:#fb923c,color:#fff7ed,stroke-width:2px;
    classDef decision fill:#1e1b4b,stroke:#818cf8,color:#eef2ff,stroke-width:2px;
    classDef success fill:#064e3b,stroke:#10b981,color:#ecfdf5,stroke-width:2px;
    classDef error fill:#7f1d1d,stroke:#ef4444,color:#fef2f2,stroke-width:2px;

    class A api;
    class C,D,G,H,I cache;
    class B,E decision;
    class F error;
```

### Cache Strategy

- **Cache Hit:** Return cached event availability.
- **Cache Miss:** Read the live Redis seat counter.
- **Cache Update:** Store event status for 5 seconds.
- **Cache Invalidation:** Clear the status cache when initializing event inventory.

### How Redis Caching Works

1. The user requests event availability.
2. The application checks Redis for `status_cache:{event_id}`.
3. If cached data exists, Redis returns it immediately.
4. If cached data does not exist, the application reads `seats:{event_id}`.
5. The application creates an event status response.
6. Redis stores the response with a 5-second expiration time.
7. The next request within that period can use the cached response.

**Example Redis Keys:**

```text
seats:concert-1
status_cache:concert-1
```

This approach helps reduce repeated status calculations and improves response speed.

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.11+ |
| Backend Framework | FastAPI |
| In-Memory Database | Redis 7 |
| Message Broker | Apache Kafka 3.8 |
| Relational Database | PostgreSQL 16 |
| Kafka Client | aiokafka |
| Database Driver | psycopg2-binary |
| Containerization | Docker |
| API Documentation | Swagger UI |

---

## 📁 Project Structure

The project uses a simple and beginner-friendly folder structure.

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

### File Responsibilities

| File | Description |
|---|---|
| `main.py` | FastAPI application, Redis operations, and Kafka producer |
| `worker.py` | Kafka consumer that saves booking events to PostgreSQL |
| `init.sql` | Creates the PostgreSQL bookings table |
| `requirements.txt` | Contains Python dependencies |
| `Dockerfile` | Builds the Python application image |
| `docker-compose.yml` | Runs API, worker, Redis, Kafka, and PostgreSQL |

---

## 🔌 API Documentation

The project guide defines the following main API endpoints.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/events/{event_id}/seed` | Initializes event seat availability in Redis |
| GET | `/events/{event_id}/status` | Checks event availability using Redis caching |
| POST | `/bookings` | Creates an asynchronous ticket booking |

### 1. Initialize Event Seats

```http
POST /events/concert-1/seed?total_seats=10
```

Initializes the event with 10 available seats in Redis.

### 2. Check Event Availability

```http
GET /events/concert-1/status
```

Returns the available seat count and identifies whether the response came from the live counter or Redis cache.

### 3. Create a Booking

```http
POST /bookings
```

**Request Body:**

```json
{
  "event_id": "concert-1",
  "buyer_name": "Alex",
  "seats": 2
}
```

**Expected Response Concept:**

```json
{
  "booking_id": "generated-booking-id",
  "status": "accepted"
}
```

The booking request returns HTTP `202 Accepted` when it is queued for asynchronous processing.

**Note:** The guide also describes checking a booking through `GET /bookings/{booking_id}` during testing. Its implementation is not included in the provided `main.py` example, so this endpoint should be added before claiming it is available in the application.

---

## 🗄️ Database Design

PostgreSQL stores permanent booking records in the `bookings` table.

### Bookings Table

| Column | Data Type | Description |
|---|---|---|
| id | SERIAL | Primary key |
| booking_id | VARCHAR(50) | Unique booking identifier |
| event_id | VARCHAR(50) | Event identifier |
| buyer_name | VARCHAR(100) | Name of the buyer |
| seats | INTEGER | Number of seats booked |
| status | VARCHAR(30) | Booking status |
| created_at | TIMESTAMP | Booking creation time |

### Database Schema

```sql
CREATE TABLE IF NOT EXISTS bookings (
    id SERIAL PRIMARY KEY,
    booking_id VARCHAR(50) UNIQUE NOT NULL,
    event_id VARCHAR(50) NOT NULL,
    buyer_name VARCHAR(100) NOT NULL,
    seats INTEGER NOT NULL,
    status VARCHAR(30) DEFAULT 'CONFIRMED',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 📨 Kafka Event Processing

Apache Kafka is used to transfer booking information from FastAPI to the background worker.

### Kafka Topic

```text
booking.created
```

### Event Processing Flow

1. FastAPI creates a booking event.
2. The producer publishes the event to the Kafka topic.
3. The consumer worker listens to `booking.created`.
4. The worker reads the booking message.
5. The worker inserts the booking into PostgreSQL.
6. The booking is stored permanently.

This separates the quick booking request from the database-writing process.

---

## 🐳 Installation & Setup

### Prerequisites

Install the following tools before running the project:

- Python 3.11 or above
- Docker Desktop
- Git

### Step 1: Clone the Repository

Replace the placeholder with your actual GitHub repository URL.

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project Folder

```bash
cd flash-sale-tracker
```

### Step 3: Start the Application

```bash
docker compose up --build
```

Docker Compose starts the following services:

- FastAPI application
- Kafka consumer worker
- Redis
- Apache Kafka
- PostgreSQL

Wait until the worker displays its listening message in the terminal.

### Step 4: Open Swagger UI

Visit:

```text
http://localhost:8000/docs
```

Use Swagger UI to test the API endpoints.

### Step 5: Stop the Application

```bash
docker compose down
```

---

## 🧪 Testing the Application

Follow these steps to test the main project workflow.

### Test 1: Initialize Event Seats

```http
POST /events/concert-1/seed?total_seats=10
```

Expected available seats: `10`.

### Test 2: Test Redis Caching

Call the following endpoint twice within 5 seconds:

```http
GET /events/concert-1/status
```

- First request: `"source": "live_counter"`
- Second request: `"source": "redis_cache"`

### Test 3: Book Tickets

```json
{
  "event_id": "concert-1",
  "buyer_name": "Alex",
  "seats": 2
}
```

The booking is sent to Kafka for background processing.

### Test 4: Verify PostgreSQL Storage

Check the PostgreSQL `bookings` table to confirm that the Kafka worker saved the booking.

### Test 5: Test Overselling Protection

Try booking 20 seats when only 8 seats remain.

The application should reject the request and restore the deducted Redis seat count.

---

## 🎯 Learning Outcomes

Through this project, I am learning and demonstrating:

- Python backend development.
- Building REST APIs using FastAPI.
- Redis data storage and caching concepts.
- Real-time inventory management.
- Atomic Redis counter operations.
- Apache Kafka producer and consumer concepts.
- Event-driven architecture.
- Asynchronous background processing.
- PostgreSQL database integration.
- Docker and Docker Compose fundamentals.
- Communication between multiple backend services.

---

## 👩‍💻 Developer

**Gaddam Gowri Priya**

B.Tech – Computer Science and Engineering

Interested in Python Backend Development, FastAPI, SQL, Database Management, and Event-Driven Systems.

- **GitHub:** [gowripriya521](https://github.com/gowripriya521)
- **LinkedIn:** [Gaddam Gowri Priya](https://linkedin.com/in/gaddamgowripriya)
- **Portfolio:** [Visit Portfolio](https://gowripriya521.github.io/portfolio/)

---

## ⭐ Support

If you find this project useful for learning backend development and event-driven architecture, consider giving the repository a ⭐ star.

**Built to learn how modern backend systems handle real-time ticket bookings using Python and event-driven technologies.**
