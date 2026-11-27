
from sqlalchemy import Column, Integer, Text, Float, DateTime
from sqlalchemy.sql import func

from app.db.session import Base


class QueryHistory(Base):
    __tablename__ = "query_history"

    id = Column(Integer, primary_key=True, index=True)

    query = Column(Text, nullable=False)

    response = Column(Text, nullable=True)

    retrieval_count = Column(Integer, nullable=True)

    response_time = Column(Float, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
