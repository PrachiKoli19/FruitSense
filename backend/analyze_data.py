
import csv
from collections import defaultdict
from pathlib import Path
from datetime import datetime


# Locate data.csv in the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSV_FILE = PROJECT_ROOT / "data.csv"


def load_data():
    """Read and validate fruit inventory records from CSV."""

    if not CSV_FILE.exists():
        raise FileNotFoundError(f"Could not find data.csv at: {CSV_FILE}")

    records = []

    with open(
        CSV_FILE,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        # Validate and clean column names
        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no header.")

        reader.fieldnames = [
            name.strip().lstrip("\ufeff") if name else name
            for name in reader.fieldnames
        ]

        required_columns = {
            "date",
            "fruit",
            "purchased_kg",
            "sold_kg",
            "spoiled_kg",
            "closing_stock_kg",
        }

        if not required_columns.issubset(reader.fieldnames):
            missing = required_columns - set(reader.fieldnames)
            raise ValueError(f"Missing CSV columns: {missing}")

        # Read each row
        for line_number, row in enumerate(reader, start=2):
            try:
                record = {
                    "date": row["date"].strip(),
                    "fruit": row["fruit"].strip(),
                    "purchased": float(row["purchased_kg"]),
                    "sold": float(row["sold_kg"]),
                    "spoiled": float(row["spoiled_kg"]),
                    "closing": float(row["closing_stock_kg"]),
                }

                # Validate date
                datetime.strptime(record["date"], "%Y-%m-%d")

                if not record["fruit"]:
                    raise ValueError("Fruit name cannot be empty.")

                # Validate quantities
                if any(
                    record[key] < 0
                    for key in ("purchased", "sold", "spoiled", "closing")
                ):
                    raise ValueError("Quantities cannot be negative.")

                records.append(record)

            except (ValueError, TypeError, KeyError) as error:
                raise ValueError(
                    f"Invalid data on CSV line {line_number}: {error}"
                ) from error

    if len(records) < 20:
        raise ValueError(
            f"Only {len(records)} entries found. "
            "At least 20 entries are required."
        )

    return records


def analyze_demand(records):
    """Calculate sales and basic restocking recommendations."""

    fruit_data = defaultdict(list)

    for record in records:
        fruit_data[record["fruit"]].append(record)

    print("\n========== FRUITSENSE DEMAND ANALYSIS ==========\n")

    for fruit, entries in sorted(fruit_data.items()):

        total_sold = sum(item["sold"] for item in entries)
        total_purchased = sum(item["purchased"] for item in entries)
        total_spoiled = sum(item["spoiled"] for item in entries)

        average_daily_sales = total_sold / len(entries)

        # Get latest closing stock based on date
        latest_entry = max(entries, key=lambda item: item["date"])
        current_stock = latest_entry["closing"]

        # Estimate next-day demand with 20% safety allowance
        estimated_demand = average_daily_sales * 1.20

        # Calculate suggested purchase quantity
        suggested_purchase = max(
            0,
            estimated_demand - current_stock
        )

        print(f"Fruit: {fruit}")
        print(f"Number of records: {len(entries)}")
        print(f"Total purchased: {total_purchased:.2f} kg")
        print(f"Total sold: {total_sold:.2f} kg")
        print(f"Total spoiled: {total_spoiled:.2f} kg")
        print(f"Average sales per record: {average_daily_sales:.2f} kg")
        print(f"Latest closing stock: {current_stock:.2f} kg")
        print(f"Estimated next-day demand: {estimated_demand:.2f} kg")
        print(f"Suggested purchase: {suggested_purchase:.2f} kg")
        print("-" * 45)


if __name__ == "__main__":
    try:
        data = load_data()

        print(f"Successfully loaded {len(data)} CSV entries.")

        analyze_demand(data)

    except (FileNotFoundError, ValueError) as error:
        print(f"\nERROR: {error}")
