
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.db.session import Base


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    service_name = Column(String, nullable=True)

    severity = Column(String, nullable=True)

    description = Column(Text, nullable=False)

    root_cause = Column(Text, nullable=True)

    resolution = Column(Text, nullable=True)

    source_url = Column(String, nullable=True)

    occurred_at = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
