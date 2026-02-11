from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, func, UniqueConstraint
from sqlalchemy.orm import relationship
from database import Base

class Link(Base):
    __tablename__ = "links"

    short_code = Column(String, primary_key=True, index=True)
    original_url = Column(String, nullable=False)
    seller_id = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now())

    # Ensure a seller gets the same short link for the same URL, 
    # but different sellers get different links for the same URL.
    __table_args__ = (
        UniqueConstraint('original_url', 'seller_id', name='unique_seller_url'),
    )

class Click(Base):
    __tablename__ = "clicks"

    id = Column(Integer, primary_key=True, index=True)
    short_code = Column(String, ForeignKey("links.short_code"))
    created_at = Column(DateTime, default=func.now())

    link = relationship("Link")
