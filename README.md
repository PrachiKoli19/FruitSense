# FruitSense – Fruit Inventory, Sales & Demand Intelligence System

## 1. Project Overview

FruitSense is a full-stack fruit inventory and demand intelligence system designed to help small fruit retailers manage their daily inventory, monitor sales, analyze customer demand and make better purchasing decisions.

Small fruit shops often face challenges such as excess inventory, fruit spoilage, unexpected stock shortages and difficulty estimating daily demand.

FruitSense addresses these challenges by providing a centralized dashboard that helps shop managers monitor inventory, track sales, identify trends and plan restocking requirements.

The project is being developed with real-world inventory management challenges in mind, including those investigated at Shree Fruit Center in Thane.

## 2. Problem Statement

Fruit retailers deal with perishable products whose demand and shelf life vary.

For example:
- Purchasing more bananas than required can result in overripe leftover stock.
- Insufficient apple inventory can lead to missed sales when customer demand increases.
- Without proper sales records, estimating the next day's purchase quantity can be difficult.
- Manual inventory tracking can make it harder to identify sales patterns and wastage.

FruitSense aims to make inventory management more organized and data-driven.

## 3. Key Features

### Dashboard
- Centralized inventory overview.
- Total stock and sales summary.
- Key inventory performance indicators.
- Visual charts and analytics.

### Fruit Inventory Management
- Manage individual fruit records.
- Monitor available quantities.
- Track inventory changes.
- Identify low-stock products.

### Purchase Management
- Record fruit purchases.
- Track purchase quantities and costs.
- Maintain inventory records.

### Sales Management
- Record fruit sales.
- Monitor sales performance.
- Analyze fruit-wise sales trends.

### Demand Forecasting
- Analyze historical sales data.
- Estimate future fruit demand.
- Identify high-demand and low-demand fruits.

### Restocking Recommendations
- Identify fruits requiring replenishment.
- Estimate suggested purchase quantities.
- Support better inventory planning.

### Spoilage Management
- Record damaged or spoiled fruit.
- Monitor inventory losses.
- Identify potential wastage.

### Demonstration Login
- Login interface for manager demonstration.
- Email and password input.
- Show/hide password functionality.
- Dashboard access after demonstration login.

**Note:** The current demonstration login is not production-grade authentication.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Build Tool | Vite |
| Programming Language | JavaScript |
| UI Icons | Lucide React |
| Charts | Recharts |
| Backend | Python |
| API Framework | FastAPI |
| ORM | SQLAlchemy |
| Data Validation | Pydantic |
| Database | SQLite |
| API Communication | REST API |


## 5. Project Structure

```text
FruitSense/
│
├── backend/
│   ├── app/
│   ├── requirements.txt
│   ├── .env.example
│   └── ...
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── ...
│   ├── package.json
│   └── ...
│
├── evidence/
│
├── research.md
├── fieldwork.md
├── data.csv
├── README.md
└── .gitignore
```

## 6. Installation and Setup

### Prerequisites

Install the following:
- Python 3.10 or above
- Node.js and npm
- Git

### Backend Setup

Open a terminal in the project directory.

```bash
cd backend
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

If your backend uses an environment configuration file, create it using the supplied example:

```bash
copy .env.example .env
```

Start the backend using the command appropriate for your application. For a FastAPI application:

```bash
uvicorn app.main:app --reload
```

### Frontend Setup

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

## 7. How the System Works

1. The manager opens the FruitSense application.
2. The manager enters the demonstration login credentials.
3. The dashboard displays inventory and sales information.
4. Fruit purchases and sales are recorded.
5. The system analyzes available inventory and historical sales.
6. Demand insights help identify potential stock shortages and excess inventory.
7. Restocking recommendations support future purchasing decisions.

## 8. Real-World Fieldwork

The project is informed by fieldwork conducted at:

- **Business:** Shree Fruit Center
- **Shop owner:** Ramesh
- **Location:** Thane, Maharashtra
- **Visit date:** 16 December 2026

The investigation focuses on understanding daily fruit purchasing, inventory management, customer demand, unsold stock and fruit wastage.

The collected real-world data is documented separately in `fieldwork.md` and `data.csv`.

## 9. Future Enhancements

- Advanced demand forecasting using machine learning.
- Sales trend analysis by day and season.
- Automated low-stock notifications.
- Profit and loss analysis.
- Supplier and purchase history management.
- Production-grade authentication and role-based access.
- Cloud deployment and database backups.

## 10. Project Objective

The main objective of FruitSense is to help small fruit retailers make better inventory decisions using their own business data.

By combining inventory management, sales analysis and demand forecasting, FruitSense aims to reduce avoidable wastage, improve stock availability and support more efficient daily operations.

## 11. Data Analysis and Execution Output

FruitSense includes a Python-based data analysis module that reads fruit inventory records from `data.csv`.

The analysis is performed using Python's CSV module and collection utilities.

### Execution Command

```bash
python backend/analyze_data.py
```

### Analysis Performed

The program calculates:

- Total purchased quantity for each fruit.
- Total sold quantity.
- Total spoiled quantity.
- Average sales per record.
- Latest closing stock.
- Estimated next-day demand.
- Suggested purchase quantity.

### Sample Execution Output

```text
Successfully loaded 20 CSV entries.

========== FRUITSENSE DEMAND ANALYSIS ==========

Fruit: Mango
Number of records: 5
Total purchased: 75.00 kg
Total sold: 48.00 kg
Total spoiled: 6.00 kg
Average sales per record: 9.60 kg
Latest closing stock: 21.00 kg
Estimated next-day demand: 11.52 kg
Suggested purchase: 0.00 kg
```

Note: The above output is from the sample dataset used during development. Replace it with output generated using the final genuine fieldwork dataset before submission.

## 12. Limitations

- Demand forecasting currently uses a simple average-based calculation with a 20% safety allowance.
- The forecasting method is not a trained machine learning model.
- Forecast accuracy depends on the quality and quantity of historical data.
- Unexpected changes in weather, seasonal demand and market prices are not automatically considered.
- The current demonstration login is not production-grade authentication.
- The system requires further testing with larger real-world datasets.

## 13. Demo Video

**Project Demonstration:** (https://drive.google.com/file/d/1b634kGxTyDeZV1EsNpL6_Rcfe6gu2kvC/view?usp=sharing)

The demonstration will cover:

1. Manager demonstration login.
2. Dashboard overview.
3. Fruit inventory management.
4. Purchase and sales recording.
5. Spoilage management.
6. Demand analysis and restocking recommendations.

## 14. Research and Fieldwork Documentation

- [Problem Research](research.md)
- [Fieldwork Documentation](fieldwork.md)
- [Data Collection Method](data_collection.md)
- [Collected Dataset](data.csv)
- [Project Reflection](reflection.md)
