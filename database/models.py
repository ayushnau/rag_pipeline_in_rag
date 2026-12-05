from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Text, Computed, Index
from pgvector.sqlalchemy import Vector
from sqlalchemy.dialects.postgresql import TSVECTOR



class Base(DeclarativeBase):
    pass


class ChunkModel(Base):
    __tablename__ = "chunks"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    text: Mapped[str] = mapped_column(Text)
    source: Mapped[str] = mapped_column(String)
    embedding: Mapped[list[float]] = mapped_column(Vector())
    search_vector: Mapped[str] = mapped_column(
        TSVECTOR,
        Computed(
            "to_tsvector('english', text)",
            persisted=True
        ),
        nullable=True
    )



__table_args__ = (
    Index(
        "idx_chunks_search_vector",
        "search_vector",
        postgresql_using="gin"
    ),
)