from sqlalchemy import Column, Integer, String,DateTime

from sqlalchemy.sql import func
from app.db.session import Base
from sqlalchemy.orm import relationship


class Document(Base):
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    
    title = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    source_url = Column(String, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
        
    )
    
    
    chunks = relationship(
        "DocumentChunk",
        back_populates="document",
        cascade="all, delete-orphan"
    )