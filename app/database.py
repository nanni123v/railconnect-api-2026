
from sqlmodel import SQLModel, create_engine, Session

# SQLite database file
DATABASE_URL = "sqlite:///./railconnect.db"

# Database engine
engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False}
)

# Create database tables
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

# Provide database session
def get_session():
    with Session(engine) as session:
        yield session

