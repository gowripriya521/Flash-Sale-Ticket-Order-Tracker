from app.database.connection import engine
from sqlmodel import Session

try:
    with Session(engine) as session:
        print("Database connected successfully!")

except Exception as error:
    print("Database connection failed:", error)