from connection import engine
from models import Base

# ⚠️ CRITICAL: import the model so it gets registered on Base.metadata
from models import ChunkModel  # noqa: F401

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Tables created (or already existed).")

if __name__ == "__main__":
    create_tables()