import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
csv_path = os.path.join(BASE_DIR, "database", "medicines.csv")

med_db = pd.read_csv(csv_path)


def detect_unnecessary_medicines(medicine_list):

    warnings = []

    categories_seen = {}

    for med in medicine_list:

        row = med_db[med_db["brand"].str.lower() == med.lower()]

        if row.empty:
            continue

        category = row.iloc[0]["category"]

        if category in categories_seen:

            warnings.append({
                "medicine_1": categories_seen[category],
                "medicine_2": med,
                "category": category,
                "warning": "Possible unnecessary medicines for same condition"
            })

        else:
            categories_seen[category] = med

    return warnings