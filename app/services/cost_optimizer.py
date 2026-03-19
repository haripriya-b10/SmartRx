import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
csv_path = os.path.join(BASE_DIR, "database", "medicines.csv")

med_db = pd.read_csv(csv_path)

def find_cheaper_alternatives(medicine_list):

    results = []
    total_original_cost = 0
    total_optimized_cost = 0

    for med in medicine_list:

        row = med_db[med_db["brand"].str.lower() == med.lower()]

        if row.empty:
            continue

        salt = row.iloc[0]["salt"]
        price = row.iloc[0]["price"]

        total_original_cost += price

        # find cheaper medicines with same salt
        alternatives = med_db[med_db["salt"] == salt].sort_values(by="price")

        cheapest = alternatives.iloc[0]

        total_optimized_cost += cheapest["price"]

        results.append({
    "prescribed": str(med),
    "salt": str(salt),
    "original_price": int(price),
    "cheapest_option": str(cheapest["brand"]),
    "cheapest_price": int(cheapest["price"])
    })

    savings = total_original_cost - total_optimized_cost

    return {
    "analysis": results,
    "original_cost": int(total_original_cost),
    "optimized_cost": int(total_optimized_cost),
    "savings": int(savings)
}