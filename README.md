<<<<<<< HEAD
# FruitSense — Fruit Inventory, Sales & Demand Intelligence

A complete, runnable full-stack implementation based on the supplied FruitSense guide.

## Features
- Fruit master and vendor-specific settings
- Purchase entry that creates dated inventory batches
- Live stock calculated from batch quantities
- FEFO (First Expiry, First Out) sales allocation across batches
- Spoilage recording against a batch
- Weekly sales analytics
- Weighted moving-average demand forecast
- Restocking suggestions using lead time, safety stock and target stock
- Dashboard summary and charts
- SQLite by default; PostgreSQL supported through `DATABASE_URL`

## Stack
- Backend: Python 3.10+, FastAPI, SQLAlchemy, Pydantic
- Frontend: React, Vite, Recharts
- Database: SQLite by default (no separate database installation required)

## Run on Windows

### 1. Backend
Open a terminal in `fruitsense`:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m app.seed
uvicorn app.main:app --reload --port 8000
```

Backend: http://localhost:8000  
Swagger API docs: http://localhost:8000/docs

### 2. Frontend
Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

## Run on macOS / Linux

Backend activation:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.seed
uvicorn app.main:app --reload --port 8000
```

Then in another terminal:

```bash
cd frontend
npm install
npm run dev
```

## Database configuration
The default `.env.example` uses SQLite:

```env
DATABASE_URL=sqlite:///./fruitsense.db
DEFAULT_VENDOR_ID=1
```

For PostgreSQL, replace it with a URL such as:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/fruitsense
```

Create the PostgreSQL database `fruitsense` before starting the backend.

## Demo data
`python -m app.seed` creates a demo vendor, 10 fruit types, vendor settings, and a few starter purchase batches. It is safe to run more than once.

## Main workflow
1. Open **Fruits** and manage fruit types and vendor stock settings.
2. Open **Purchases** and record incoming fruit quantities, unit cost and expiry date.
3. Open **Sales** and record daily sold quantities. The backend consumes the oldest-expiring batches first.
4. Open **Spoilage** to record damaged/expired stock against a batch.
5. Open **Analytics** for weekly sales and demand forecasts.
6. Open **Restocking** for suggested quantities.

## API overview
- `GET/POST/PUT /api/fruits`
- `GET/PUT /api/vendor-fruits`
- `GET/POST /api/purchases`
- `GET /api/inventory`
- `GET/POST /api/sales`
- `GET/POST /api/spoilage`
- `GET /api/analytics/weekly`
- `GET /api/predictions`
- `GET /api/restocking`
- `GET /api/dashboard`

## Notes
- All quantities are stored in the fruit's configured unit (default: kg).
- Expiry dates are used for FEFO allocation. Purchases with no expiry date use a calculated date based on the vendor's spoilage-days setting.
- The forecasting engine uses a weighted moving average over recent daily sales. It is a practical baseline, not a trained machine-learning model.
- This is a demo-ready project foundation. Before production deployment, add authentication, role-based authorization, audit logging, backups, deployment configuration and stricter operational monitoring.
=======
# FruitSense
>>>>>>> origin/main
