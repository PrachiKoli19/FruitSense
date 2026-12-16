from sqlalchemy import Column, Integer, String, Boolean, Numeric, ForeignKey
from app.database import Base

class FruitMaster(Base):
    __tablename__ = "fruit_master"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    default_spoilage_days = Column(Integer, nullable=False, default=5)
    unit = Column(String(20), nullable=False, default="kg")

class VendorFruitSetting(Base):
    __tablename__ = "vendor_fruit_settings"
    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False, index=True)
    fruit_id = Column(Integer, ForeignKey("fruit_master.id"), nullable=False, index=True)
    spoilage_days = Column(Integer, nullable=False)
    safety_stock = Column(Numeric(10, 2), nullable=False, default=3)
    lead_time_days = Column(Integer, nullable=False, default=1)
    target_stock = Column(Numeric(10, 2), nullable=False, default=20)
    is_active = Column(Boolean, nullable=False, default=True)
