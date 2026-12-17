CREATE TABLE IF NOT EXISTS events (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    total_tickets INTEGER
);

CREATE TABLE IF NOT EXISTS bookings (
    id VARCHAR(100) PRIMARY KEY,
    event_id INTEGER,
    user_id INTEGER,
    status VARCHAR(30)
);

-- CREATE TABLE IF NOT EXISTS bookings (
--     id SERIAL PRIMARY KEY,
--     booking_id VARCHAR(50) UNIQUE NOT NULL,
--     event_id VARCHAR(50) NOT NULL,
--     buyer_name VARCHAR(100) NOT NULL,
--     seats INTEGER NOT NULL,
--     status VARCHAR(30) DEFAULT 'CONFIRMED',
--     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
-- );