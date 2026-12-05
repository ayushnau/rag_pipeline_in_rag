from sqlalchemy import func, select, text
from database.connection import SessionLocal
from database.models import ChunkModel

def keyword_search(query_string, limit=10):
    db = SessionLocal()
    try:
        # websearch_to_tsquery is perfect for user inputs. 
        # It safely handles phrases like "python AND sql" or "ayush resume"
        ts_query = func.websearch_to_tsquery('english', query_string)
        
        # We select the chunk and use ts_rank to score how well it matches
        stmt = (
            select(
                ChunkModel, 
                func.ts_rank(ChunkModel.search_vector, ts_query).label("rank")
            )
            # The .op('@@') translates to the Postgres match operator (search_vector @@ ts_query)
            .where(ChunkModel.search_vector.op('@@')(ts_query))
            .order_by(text("rank DESC")) # Highest rank first
            .limit(limit)
        )
        
        results = db.execute(stmt).all()
        return results
    finally:
        db.close()