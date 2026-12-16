from datetime import date, timedelta
from sqlalchemy import func
from app.models import Sale, FruitMaster, VendorFruitSetting
from app.services.inventory_service import stock_by_fruit

def weighted_moving_average(values):
    # Most recent value receives the largest weight.
    if not values:
        return 0.0
    weights = list(range(1, len(values) + 1))
    return sum(v*w for v, w in zip(values, weights)) / sum(weights)

def build_predictions(db, vendor_id, days=7):
    today = date.today()
    start = today - timedelta(days=27)
    fruits = db.query(FruitMaster).all()
    stock = stock_by_fruit(db, vendor_id)
    output = []
    for fruit in fruits:
        daily = db.query(Sale.sale_date, func.sum(Sale.quantity)).filter(
            Sale.vendor_id == vendor_id, Sale.fruit_id == fruit.id,
            Sale.sale_date >= start, Sale.sale_date < today
        ).group_by(Sale.sale_date).all()
        by_day = {d: float(q) for d, q in daily}
        values = [by_day.get(start + timedelta(days=i), 0.0) for i in range(28)]
        avg = weighted_moving_average(values[-7:])
        setting = db.query(VendorFruitSetting).filter_by(vendor_id=vendor_id, fruit_id=fruit.id).first()
        output.append({
            "fruit_id": fruit.id, "fruit_name": fruit.name,
            "average_daily_demand": round(avg, 2),
            "forecast_quantity": round(avg * days, 2),
            "current_stock": round(float(stock.get(fruit.id, 0)), 2),
            "forecast_days": days,
            "safety_stock": float(setting.safety_stock) if setting else 0
        })
    return output
