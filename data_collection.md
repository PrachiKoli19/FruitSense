# FruitSense – Data Collection Documentation

## 1. Introduction

This document explains the process followed to collect, organize and prepare fruit inventory and sales data for the FruitSense project.

The purpose of collecting this data is to understand the daily inventory management challenges faced by small fruit retailers and use actual business records to analyze sales patterns, stock availability and fruit wastage.

The data collection activity was associated with fieldwork conducted at Shree Fruit Center, Thane, Maharashtra.

## 2. Data Source

- **Business name:** Shree Fruit Center
- **Shop owner:** Ramesh
- **Business type:** Fruit Retail Shop
- **Location:** Thane, Maharashtra, India
- **Field visit date:** 16 December 2026
- **Data collection period:** 1 month
- **Number of records:** 20 or more

The information was collected through interaction with the shop owner, available shop records and direct observation, wherever applicable.

## 3. Data Collection Methodology

The data collection process involved the following steps:

### Step 1: Understanding the Business

I visited Shree Fruit Center and interacted with the shop owner, Ramesh, to understand how daily fruit purchases, sales and inventory management are handled.

I discussed challenges related to:

- Estimating daily fruit purchase quantities.
- Tracking fruit-wise sales.
- Managing unsold fruits.
- Recording damaged or spoiled fruits.
- Maintaining sufficient stock to meet customer demand.

### Step 2: Identifying Required Data Fields

Based on the project requirements, I identified the following information for each fruit record:

1. Date of the transaction.
2. Name of the fruit.
3. Quantity purchased.
4. Quantity sold.
5. Quantity spoiled.
6. Closing stock available.

### Step 3: Collecting Records

I organized the collected information into individual records representing a fruit's inventory activity on a particular date.

Each record represents one fruit on one specific date.

For example, a Banana record contains the purchase quantity, sold quantity, spoiled quantity and closing stock for that date.

**Note:** The numerical example below is illustrative. It should not be treated as a verified shop transaction.

| Field | Example |
|---|---|
| Date | 2026-12-16 |
| Fruit | Banana |
| Purchased | 20 kg |
| Sold | 12 kg |
| Spoiled | 2 kg |
| Closing stock | 6 kg |

### Step 4: Organizing the Dataset

After collecting the records, I organized the information into a CSV file named `data.csv`.

The dataset contains the following columns:

| Column | Description |
|---|---|
| date | Date of the inventory record |
| fruit | Name of the fruit |
| purchased_kg | Quantity purchased in kilograms |
| sold_kg | Quantity sold in kilograms |
| spoiled_kg | Quantity spoiled in kilograms |
| closing_stock_kg | Remaining stock in kilograms |

### Step 5: Data Validation

Before performing analysis, the dataset is checked for:

- Missing required columns.
- Empty fruit names or dates.
- Invalid numerical values.
- Negative inventory quantities.
- Insufficient number of records.

The Python analysis script also checks that at least 20 records are available.

## 4. Dataset Information

The dataset is stored in:

`data.csv`

It contains records for the following fruit categories:

- Banana
- Apple
- Orange
- Mango

The dataset is designed to support fruit-wise sales and inventory analysis.

**Record count:** 20 or more records.

**Important:** The actual number of records and fruit categories should match the final CSV file.

## 5. Data Usage in FruitSense

The collected dataset is used by the FruitSense analysis program to calculate:

- Total purchased quantity.
- Total sold quantity.
- Total spoiled quantity.
- Average sales per record.
- Latest closing stock.
- Estimated next-day demand.
- Suggested purchase quantity.

The analysis uses historical sales and current stock to provide basic purchasing recommendations.

## 6. Data Analysis Method

The Python script `backend/analyze_data.py` reads the CSV file and groups records according to fruit names.

It calculates average sales using:

Average Sales = Total Sold Quantity / Number of Records

Estimated next-day demand is calculated using a 20% safety allowance:

Estimated Demand = Average Sales × 1.20

Suggested purchase quantity is calculated as:

Suggested Purchase = Maximum of (0, Estimated Demand − Latest Closing Stock)

These calculations provide a simple baseline for inventory planning. They are not a trained machine-learning model.

## 7. Data Limitations

The dataset has certain limitations:

1. The accuracy of the analysis depends on the accuracy of the collected records.
2. The dataset may not capture seasonal changes in customer demand.
3. Unexpected events and weather conditions may affect actual sales.
4. The current forecasting calculation uses a simple average and safety allowance.
5. The current dataset does not include all business expenses, profit margins or supplier details.

The system is intended as a decision-support tool rather than a replacement for the shop owner's business judgment.

## 8. Conclusion

The data collection process provides the foundation for developing FruitSense as a practical inventory and demand intelligence system.

By organizing fruit-wise purchase, sales, spoilage and closing stock information, the system can identify inventory patterns and estimate future stock requirements.

The main objective is to help small fruit retailers make more informed purchasing decisions, improve stock availability and reduce avoidable fruit wastage.