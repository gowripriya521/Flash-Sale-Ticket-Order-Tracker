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

### High-Level System Architecture

The Flash-Sale Ticket & Order Tracker follows an event-driven backend architecture designed to handle high-demand ticket reservations efficiently.

Redis manages real-time seat availability, Apache Kafka handles asynchronous booking events, and PostgreSQL maintains permanent booking records.

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'darkMode': true, 'background': '#0d1117', 'lineColor': '#38bdf8', 'textColor': '#f8fafc', 'clusterBkg': '#161b22', 'clusterBorder': '#30363d'}}}%%

flowchart TD

    classDef clientBox fill:#0c2d48,stroke:#38bdf8,stroke-width:2px,color:#f0f9ff,rx:8,ry:8;
    classDef apiBox fill:#082f49,stroke:#06b6d4,stroke-width:2px,color:#ecfeff,rx:8,ry:8;
    classDef redisBox fill:#451a03,stroke:#f59e0b,stroke-width:2px,color:#fffbeb,rx:8,ry:8;
    classDef kafkaBox fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#eef2ff,rx:8,ry:8;
    classDef workerBox fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5,rx:8,ry:8;
    classDef dbBox fill:#172554,stroke:#60a5fa,stroke-width:2px,color:#eff6ff,rx:8,ry:8;

    subgraph ClientLayer ["🌐 Client Layer"]
        Client["👤 User / Client<br/>• Ticket Booking Requests<br/>• Event Availability Checks"]:::clientBox
    end

    subgraph ApplicationLayer ["⚡ Application Layer"]
        API["🚀 FastAPI Server<br/>• REST API Endpoints<br/>• Pydantic Validation<br/>• Booking Request Processing"]:::apiBox
    end

    subgraph InventoryLayer ["⚡ Real-Time Inventory & Cache"]
        Redis[("🔴 Redis 7<br/>• Live Seat Counters<br/>• Seat Reservation<br/>• Event Status Cache")]:::redisBox
    end

    subgraph MessagingLayer ["📦 Event Streaming Layer"]
        Kafka["📨 Apache Kafka<br/>• booking.created Topic<br/>• Asynchronous Event Delivery"]:::kafkaBox
    end

    subgraph ProcessingLayer ["⚙️ Background Processing Layer"]
        Worker["🧵 Python Consumer Worker<br/>• Consume Booking Events<br/>• Process Booking Messages<br/>• Save Booking Records"]:::workerBox
    end

    subgraph StorageLayer ["🗄️ Database Layer"]
        DB[("🐘 PostgreSQL 16<br/>• Booking Records<br/>• Event IDs<br/>• Customer Details<br/>• Booking Status")]:::dbBox
    end

    Client -->|"1. HTTP REST Requests"| API

    API <-->|"2. Check / Reserve Seats<br/>Read & Update Cache"| Redis

    API -->|"3. Publish Booking Event"| Kafka

    Kafka -->|"4. Deliver Booking Message"| Worker

    Worker -->|"5. Insert Booking Record"| DB

    API -->|"6. Immediate API Response"| Client
```

### Architecture Components

| Component | Responsibility |
|---|---|
| FastAPI Server | Receives HTTP requests, validates booking data using Pydantic, manages API endpoints, and publishes booking events. |
| Redis 7 | Maintains real-time seat counters, manages seat availability, and caches event status for faster responses. |
| Apache Kafka | Acts as an event streaming platform that transfers booking events from the FastAPI producer to the background consumer. |
| Kafka Producer | Publishes booking-created events to the `booking.created` Kafka topic. |
| Python Consumer Worker | Continuously listens to Kafka messages, processes booking events, and saves booking information into PostgreSQL. |
| PostgreSQL 16 | Stores permanent booking records, including booking ID, event ID, buyer name, seat count, booking status, and creation timestamp. |
| Docker Compose | Orchestrates the FastAPI application, Redis, Kafka, PostgreSQL, and background worker containers. |

### Data Flow Explanation

1. **Client Request:** The user sends a ticket booking request to the FastAPI application.
2. **Seat Reservation:** FastAPI communicates with Redis to check and update available seats.
3. **Event Publishing:** If seats are available, FastAPI publishes a booking event to the Kafka topic.
4. **Background Processing:** The Python consumer worker receives and processes the booking event.
5. **Database Persistence:** The worker inserts the booking details into PostgreSQL.
6. **API Response:** FastAPI returns an immediate booking acceptance response without waiting for the background database operation to finish.

### Architecture Benefits

- **Fast Response Handling:** Separates API request processing from background database persistence.
- **Real-Time Inventory Management:** Uses Redis for fast seat availability updates.
- **Asynchronous Event Processing:** Uses Kafka to transfer booking events between services.
- **Reliable Data Storage:** Maintains permanent booking records in PostgreSQL.
- **Scalable Backend Design:** Separates request handling, inventory management, event streaming, and database operations.
- **Containerized Deployment:** Runs the application services together using Docker Compose.

### Architecture Components

1. **FastAPI:** Receives booking requests and validates user input.
2. **Redis:** Maintains live seat counters and cached event status.
3. **Apache Kafka:** Transfers booking events for asynchronous processing.
4. **Consumer Worker:** Reads booking events and saves booking records.
5. **PostgreSQL:** Maintains permanent booking information.
6. **Docker Compose:** Runs the application services together.


## 🔄 Booking Workflow

### Detailed Ticket Booking & Order Processing Workflow

The booking lifecycle combines synchronous Redis seat reservation with asynchronous Kafka event processing and PostgreSQL persistence.

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': { 'darkMode': true, 'background': '#0d1117', 'lineColor': '#38bdf8', 'textColor': '#f8fafc', 'clusterBkg': '#161b22', 'clusterBorder': '#30363d' }}}%%

flowchart TD

    classDef request fill:#082f49,stroke:#06b6d4,stroke-width:2px,color:#ecfeff,rx:8,ry:8;
    classDef redis fill:#7c2d12,stroke:#fb923c,stroke-width:2px,color:#fff7ed,rx:8,ry:8;
    classDef decision fill:#1e1b4b,stroke:#818cf8,stroke-width:2px,color:#eef2ff,rx:8,ry:8;
    classDef success fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5,rx:8,ry:8;
    classDef error fill:#7f1d1d,stroke:#ef4444,stroke-width:2px,color:#fef2f2,rx:8,ry:8;
    classDef kafka fill:#312e81,stroke:#818cf8,stroke-width:2px,color:#eef2ff,rx:8,ry:8;
    classDef worker fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ecfdf5,rx:8,ry:8;
    classDef database fill:#172554,stroke:#60a5fa,stroke-width:2px,color:#eff6ff,rx:8,ry:8;

    subgraph Stage1 ["🎫 Stage 1: Event Initialization"]
        Seed["POST /events/{event_id}/seed<br/>• Initialize Total Seats"]:::request
        Inventory["Redis Seat Counter<br/>• Store Available Seats"]:::redis
        Seed --> Inventory
    end

    subgraph Stage2 ["⚡ Stage 2: Ticket Booking Request"]
        Request["POST /bookings<br/>• Event ID<br/>• Buyer Name<br/>• Requested Seats"]:::request
        Reserve["Redis DECRBY<br/>• Atomically Reserve Seats"]:::redis
        Check{"Remaining Seats<br/>>= 0?"}:::decision

        Request --> Reserve --> Check
    end

    subgraph Stage3 ["⚖️ Stage 3: Seat Availability Decision"]
        Rollback["Redis INCRBY<br/>• Restore Reserved Seats"]:::redis
        SoldOut["❌ Booking Rejected<br/>• Insufficient Seats"]:::error
        Accepted["✅ Seat Reservation Successful<br/>• Continue Booking"]:::success

        Check -->|"No"| Rollback --> SoldOut
        Check -->|"Yes"| Accepted
    end

    subgraph Stage4 ["📨 Stage 4: Kafka Event Publishing"]
        Publish["Kafka Producer<br/>• Generate Booking ID<br/>• Publish booking.created"]:::kafka
        Response["HTTP 202 Accepted<br/>• Booking Queued"]:::success

        Accepted --> Publish
        Publish --> Response
    end

    subgraph Stage5 ["⚙️ Stage 5: Background Processing"]
        Consumer["Python Kafka Consumer<br/>• Listen to booking.created"]:::worker
        Process["Read Booking Event<br/>• Extract Booking Details"]:::worker

        Consumer --> Process
    end

    subgraph Stage6 ["🗄️ Stage 6: PostgreSQL Persistence"]
        Save["Insert Booking Record<br/>• Booking ID<br/>• Event ID<br/>• Buyer Name<br/>• Seat Quantity"]:::database
        Confirm["Booking Record Saved<br/>• Status: CONFIRMED"]:::success

        Save --> Confirm
    end

    Inventory -. "Available Inventory" .-> Request
    Publish --> Consumer
    Process --> Save

```

### Booking Workflow Explanation

| Stage | Endpoint / Trigger | What Happens |
|---|---|---|
| 1. Event Initialization | `POST /events/{event_id}/seed` | Initializes the available ticket count in Redis. |
| 2. Booking Request | `POST /bookings` | Receives event ID, buyer name, and requested seats. |
| 3. Seat Reservation | Redis `DECRBY` | Atomically decreases the available seat counter. |
| 4. Availability Check | Redis Response | Rejects insufficient inventory and restores the seat counter. |
| 5. Event Publishing | Kafka Producer | Publishes the booking event to `booking.created`. |
| 6. Background Processing | Kafka Consumer | Reads and processes the booking event. |
| 7. Database Persistence | PostgreSQL | Saves the permanent booking record. |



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
