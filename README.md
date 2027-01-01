# 🎟️ Flash-Sale Ticket & Order Tracker 
          
### Real-Time Ticket Booking | Event-Driven Architecture | Python Backend Development
   
A real-time ticket booking and order tracking backend system built using **Python, FastAPI, Redis, Apache Kafka, PostgreSQL, and Docker**.
 
This project demonstrates how modern backend technologies work together to handle high-demand ticket reservations, manage live seat availability, prevent overselling, and process booking orders asynchronously using an event-driven architecture. 

---           
   
## 📌 Project Overview   

Imagine thousands of users trying to book concert tickets at the same time. Processing every booking request directly through a database can create performance bottlenecks and slow down the application.

The **Flash-Sale Ticket & Order Tracker** addresses this challenge by separating real-time seat reservation from permanent database operations.

The system uses:

- **FastAPI** to receive and process ticket booking requests.
- **Redis** to manage real-time seat availability and caching.
- **Apache Kafka** to publish and transfer booking events.
- **Python Consumer Worker** to process booking events in the background.
- **PostgreSQL** to permanently store booking records.
- **Docker Compose** to run all application services together.

The main objective is to understand practical backend engineering concepts, including real-time inventory management, caching, asynchronous processing, message streaming, and database persistence.

---

## ✨ Key Features

- 🎫 **Real-Time Ticket Reservation:** Manage available ticket inventory using Redis.
- ⚡ **Fast API Responses:** Return booking acceptance without waiting for database persistence.
- 🔒 **Overselling Prevention:** Use Redis atomic seat counter operations to prevent negative inventory.
- 🚀 **Redis Caching:** Improve event availability checks through cached responses.
- 📨 **Event-Driven Architecture:** Publish booking events using Apache Kafka.
- ⚙️ **Background Processing:** Process booking events through a Python Kafka consumer.
- 🗄️ **PostgreSQL Persistence:** Store permanent booking and order information.
- 🐳 **Docker Containerization:** Run the complete backend infrastructure using Docker Compose.
- 📖 **API Documentation:** Explore and test REST APIs using FastAPI Swagger UI.

---

## 🏗️ System Architecture

### High-Level System Architecture

The system follows an event-driven architecture where FastAPI handles incoming requests, Redis manages real-time seat inventory, Kafka transfers booking events, and a Python consumer worker saves booking information into PostgreSQL.

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'background': '#0d1117', 'lineColor': '#38bdf8', 'textColor': '#f8fafc'}}}%%

flowchart TD

    subgraph ClientLayer ["🌐 Client Layer"]
        Client["👤 Ticket Buyer<br/>Booking Requests<br/>Event Availability<br/>Swagger UI"]
    end

    subgraph APILayer ["⚡ REST API Layer"]
        API["🚀 FastAPI Server<br/>Request Validation<br/>Booking Processing<br/>Kafka Producer"]
    end

    subgraph InventoryLayer ["⚡ Inventory & Cache Layer"]
        Redis[("🔴 Redis<br/>Live Seat Counter<br/>Atomic Reservation<br/>Event Status Cache")]
    end

    subgraph MessagingLayer ["📨 Event Streaming Layer"]
        Kafka["Apache Kafka<br/>booking.created Topic"]
    end

    subgraph ProcessingLayer ["⚙️ Background Processing"]
        Worker["Python Consumer Worker<br/>Event Consumption<br/>Booking Processing"]
    end

    subgraph StorageLayer ["🗄️ Database Layer"]
        DB[("🐘 PostgreSQL<br/>Permanent Booking Records")]
    end

    Client -->|"1. HTTP Request"| API
    API <-->|"2. Check / Reserve Seats"| Redis
    API -->|"3. Publish Booking Event"| Kafka
    Kafka -->|"4. Consume Event"| Worker
    Worker -->|"5. Save Booking"| DB
    API -->|"6. API Response"| Client
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| FastAPI | Handles REST API requests, validates booking data, and publishes booking events. |
| Redis | Manages live seat availability, atomic seat reservation, and event status caching. |
| Apache Kafka | Transfers booking events asynchronously through the `booking.created` topic. |
| Python Consumer Worker | Consumes Kafka messages and saves booking information. |
| PostgreSQL | Stores permanent booking and order records. |
| Docker Compose | Orchestrates the application and supporting services. |

---

## 🔄 Booking Workflow

### Detailed Ticket Booking & Order Processing Workflow

The booking workflow separates the immediate seat reservation process from asynchronous database operations.

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'background': '#0d1117', 'lineColor': '#38bdf8', 'textColor': '#f8fafc'}}}%%

flowchart TD

    subgraph Stage1 ["🎫 Stage 1: Event Initialization"]
        Seed["POST /events/{event_id}/seed<br/>Initialize Total Seats"]
        Inventory["Redis Seat Counter<br/>Store Available Seats"]
        Seed --> Inventory
    end

    subgraph Stage2 ["⚡ Stage 2: Booking Request"]
        Request["POST /bookings<br/>Event ID<br/>Buyer Name<br/>Requested Seats"]
        Reserve["Redis DECRBY<br/>Reserve Requested Seats"]
        Check{"Remaining Seats<br/>>= 0?"}
        Request --> Reserve --> Check
    end

    subgraph Stage3 ["⚖️ Stage 3: Seat Availability"]
        Rollback["Redis INCRBY<br/>Restore Reserved Seats"]
        SoldOut["❌ Booking Rejected<br/>Insufficient Seats"]
        Accepted["✅ Seat Reservation Successful"]
        Check -->|"No"| Rollback --> SoldOut
        Check -->|"Yes"| Accepted
    end

    subgraph Stage4 ["📨 Stage 4: Kafka Publishing"]
        Publish["Kafka Producer<br/>Publish booking.created Event"]
        Response["HTTP 202 Accepted<br/>Booking Queued"]
        Accepted --> Publish --> Response
    end

    subgraph Stage5 ["⚙️ Stage 5: Background Processing"]
        Consumer["Python Kafka Consumer<br/>Listen to Booking Events"]
        Process["Read Booking Event<br/>Extract Booking Details"]
        Consumer --> Process
    end

    subgraph Stage6 ["🗄️ Stage 6: Database Persistence"]
        Save["Insert Booking Record<br/>Booking ID<br/>Event ID<br/>Buyer Name<br/>Seat Quantity"]
        Confirm["Booking Record Saved<br/>Status: CONFIRMED"]
        Save --> Confirm
    end

    Inventory -.-> Request
    Publish --> Consumer
    Process --> Save
```

### Booking Workflow Explanation

| Stage | Process | Description |
|---|---|---|
| 1 | Event Initialization | Initializes the available ticket count in Redis. |
| 2 | Booking Request | Receives event ID, buyer name, and requested seats. |
| 3 | Seat Reservation | Redis DECRBY decreases the available seat counter. |
| 4 | Availability Check | Rejects insufficient inventory and restores the seat counter. |
| 5 | Kafka Publishing | Publishes the booking event to the Kafka topic. |
| 6 | Background Processing | Python consumer reads and processes the booking event. |
| 7 | Database Persistence | PostgreSQL stores the permanent booking record. |

---

## ⚡ Redis Cache & Event Availability Workflow

### Real-Time Event Status & Caching Strategy

Redis caching improves event availability checks by reducing repeated processing and returning cached responses when available.

```mermaid
%%{init: {'theme': 'dark', 'themeVariables': {'background': '#0d1117', 'lineColor': '#38bdf8', 'textColor': '#f8fafc'}}}%%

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

- **Cache Hit:** Returns cached event availability.
- **Cache Miss:** Reads the live Redis seat counter.
- **Cache Update:** Stores event status for 5 seconds.
- **Cache Invalidation:** Clears the status cache when initializing event inventory.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Backend programming language |
| FastAPI | REST API development |
| Redis 7 | Real-time inventory and caching |
| Apache Kafka 3.8 | Event streaming and messaging |
| PostgreSQL 16 | Relational database |
| aiokafka | Asynchronous Kafka producer and consumer |
| psycopg2 | PostgreSQL connectivity |
| Pydantic | Request data validation |
| Uvicorn | ASGI application server |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |

---

## 📂 Project Structure

```text
flash-sale-tracker/
│
├── docker-compose.yml
│
├── Dockerfile
│
├── requirements.txt
│
├── init.sql
│
├── main.py
│
└── worker.py
```

### File Responsibilities

| File | Description |
|---|---|
| `main.py` | FastAPI application, REST endpoints, Redis operations, and Kafka producer. |
| `worker.py` | Kafka consumer and background PostgreSQL operations. |
| `init.sql` | Initializes the PostgreSQL bookings table. |
| `requirements.txt` | Contains Python dependencies. |
| `Dockerfile` | Defines the Python application container. |
| `docker-compose.yml` | Configures and runs all application services. |

---

## 🔌 API Documentation

The application provides REST API endpoints for event initialization, seat availability, and ticket booking.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/events/{event_id}/seed` | Initialize event seat inventory. |
| GET | `/events/{event_id}/status` | Retrieve live event availability. |
| POST | `/bookings` | Submit a ticket booking request. |
| GET | `/bookings/{booking_id}` | Retrieve booking details, as described in the testing guide. |

### 1. Initialize Event Seats

```http
POST /events/concert-1/seed?total_seats=10
```

Example response:

```json
{
  "event_id": "concert-1",
  "available_seats": 10
}
```

### 2. Check Event Availability

```http
GET /events/concert-1/status
```

Example response:

```json
{
  "source": "live_counter",
  "data": {
    "event_id": "concert-1",
    "remaining_seats": 10
  }
}
```

### 3. Create a Ticket Booking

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

The API processes the reservation and publishes a booking event to Kafka when seats are available.

### 4. Verify Booking Information

```http
GET /bookings/{booking_id}
```

Use the returned booking ID to verify the saved booking record, provided this endpoint is implemented in the application.

---

## 🗄️ Database Design

### PostgreSQL – Bookings Table

PostgreSQL stores permanent booking information after the Kafka consumer processes the booking event.

| Column | Data Type | Description |
|---|---|---|
| id | SERIAL | Primary key |
| booking_id | VARCHAR(50) | Unique booking identifier |
| event_id | VARCHAR(50) | Event identifier |
| buyer_name | VARCHAR(100) | Customer name |
| seats | INTEGER | Number of booked seats |
| status | VARCHAR(30) | Booking status |
| created_at | TIMESTAMP | Booking creation timestamp |

### Database Initialization

The `init.sql` file creates the bookings table automatically when PostgreSQL initializes its Docker data directory for the first time.

---

## 📨 Kafka Event Processing

Apache Kafka is used to transfer booking events between the FastAPI application and the background consumer.

### Kafka Producer

The producer is responsible for:

- Receiving booking requests through FastAPI.
- Reserving available seats using Redis.
- Publishing booking events to the `booking.created` topic.
- Returning an HTTP 202 Accepted response after the event is queued.

### Kafka Consumer

The consumer is responsible for:

- Listening to the `booking.created` topic.
- Reading booking event messages.
- Extracting booking information.
- Saving booking records into PostgreSQL.

This separation allows the API to respond without waiting for the permanent database write.

---

## 🐳 Installation & Setup

### Prerequisites

Make sure the following tools are installed:

- Python 3.11 or above
- Docker Desktop
- Git
- VS Code (recommended)

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project Directory

```bash
cd flash-sale-tracker
```

### Step 3: Start the Application

Run the following command:

```bash
docker compose up --build
```

Docker Compose starts the following services:

- FastAPI
- Redis
- Apache Kafka
- PostgreSQL
- Python Consumer Worker

Wait until the services are ready and the consumer worker starts listening for Kafka messages.

### Step 4: Open Swagger UI

Open the following URL in your browser:

```text
http://localhost:8000/docs
```

Use Swagger UI to test the available API endpoints.

### Step 5: Stop the Application

```bash
docker compose down
```

---

## 🧪 Testing the Application

Follow these steps to test the complete booking workflow.

**Test 1: Initialize Event Inventory**

```http
POST /events/concert-1/seed?total_seats=10
```

Initial available seats: 10.

**Test 2: Check Live Availability**

```http
GET /events/concert-1/status
```

Check the available seat count.

**Test 3: Create a Booking**

```json
{
  "event_id": "concert-1",
  "buyer_name": "Alex",
  "seats": 2
}
```

Expected reservation: 2 seats.

**Test 4: Verify Remaining Seats**

Check the event status again.

Expected remaining seats: 8.

**Test 5: Verify Kafka Processing**

Check the worker logs to confirm that the booking event is consumed.

**Test 6: Verify PostgreSQL Persistence**

Check the PostgreSQL database to verify that the booking record is saved.

**Test 7: Test Overselling Protection**

Try booking 20 seats when only 8 seats remain.

Expected result: The booking should be rejected and the Redis seat counter should be restored.

---

## 🎯 Learning Outcomes

Through this project, I am developing practical knowledge of:

- Python Backend Development.
- REST API Development using FastAPI.
- Redis caching and in-memory data management.
- Apache Kafka producer and consumer architecture.
- Event-driven backend development.
- Asynchronous background processing.
- PostgreSQL database connectivity and operations.
- Docker and multi-container application management.
- Real-time inventory management.
- Distributed systems fundamentals.
- Backend application architecture.

---

## 👩‍💻 Developer

**Gaddam Gowri Priya**

Python Backend Development | FastAPI | SQL | Databases | Backend Engineering

- **GitHub:** [gowripriya521](https://github.com/gowripriya521)
- **LinkedIn:** [Gaddam Gowri Priya](https://www.linkedin.com/in/gaddamgowripriya/)
- **Portfolio:** [Personal Portfolio](https://gowripriya521.github.io/portfolio/)

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ Star!

**Built as a hands-on Python Backend Engineering project to explore real-time ticket booking, event-driven architecture, asynchronous processing, and modern backend technologies.**
