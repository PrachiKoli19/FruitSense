from sqlalchemy import Column, Integer, Numeric, Date, DateTime, ForeignKey, String, func
from app.database import Base

class Spoilage(Base):
    __tablename__ = "spoilage"
    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False, index=True)
    fruit_id = Column(Integer, ForeignKey("fruit_master.id"), nullable=False, index=True)
    batch_id = Column(Integer, ForeignKey("inventory_batches.id"), nullable=False)
    quantity = Column(Numeric(12, 3), nullable=False)
    reason = Column(String(250), nullable=False)
    recorded_date = Column(Date, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
