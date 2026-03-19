import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
csv_path = os.path.join(BASE_DIR, "database", "pharmacy_prices.csv")

pharmacy_db = pd.read_csv(csv_path)


def find_best_pharmacy(medicine_list):

    pharmacy_totals = {}

    for pharmacy in pharmacy_db["pharmacy"].unique():

        total = 0

        for med in medicine_list:

            row = pharmacy_db[
                (pharmacy_db["pharmacy"] == pharmacy) &
                (pharmacy_db["medicine"].str.lower() == med.lower())
            ]

            if not row.empty:
                total += int(row.iloc[0]["price"])

        pharmacy_totals[pharmacy] = total

    best_pharmacy = min(pharmacy_totals, key=pharmacy_totals.get)

    return {
        "pharmacy_prices": pharmacy_totals,
        "recommended_pharmacy": best_pharmacy,
        "lowest_total_price": pharmacy_totals[best_pharmacy]
    }