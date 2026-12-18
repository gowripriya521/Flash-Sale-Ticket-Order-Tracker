from sqlmodel import SQLModel,create_engine,Session

DATABASE_URL="postgresql+psycopg://user:password@localhost:5432/tickets_db"

engine=create_engine(DATABASE_URL,echo=True)

def create_db_tables():
    from app.database.models import Booking
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session