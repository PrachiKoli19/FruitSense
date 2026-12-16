from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base

class Vendor(Base):
    __tablename__ = "vendors"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    shop_name = Column(String(160), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
