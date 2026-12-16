from app.services.prediction_service import build_predictions
from app.models import VendorFruitSetting

def restocking_suggestions(db, vendor_id):
    predictions = build_predictions(db, vendor_id, days=7)
    result = []
    for p in predictions:
        setting = db.query(VendorFruitSetting).filter_by(
            vendor_id=vendor_id, fruit_id=p["fruit_id"], is_active=True
        ).first()
        if not setting:
            continue
        lead_demand = p["average_daily_demand"] * int(setting.lead_time_days)
        required = max(float(setting.target_stock), lead_demand + float(setting.safety_stock))
        suggested = max(0, required - p["current_stock"])
        result.append({
            **p, "lead_time_days": setting.lead_time_days,
            "target_stock": float(setting.target_stock),
            "suggested_quantity": round(suggested, 2),
            "needs_restock": suggested > 0
        })
    return result
