import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
csv_path = os.path.join(BASE_DIR, "database", "medicines.csv")

med_db = pd.read_csv(csv_path)


def check_duplicates(medicine_list):

    salts_seen = {}
    duplicates = []

    for med in medicine_list:

        row = med_db[med_db["brand"].str.lower() == med.lower()]

        if row.empty:
            continue

        salt = row.iloc[0]["salt"]

        if salt in salts_seen:
            duplicates.append({
                "medicine_1": salts_seen[salt],
                "medicine_2": med,
                "salt": salt,
                "warning": "Both medicines contain the same salt"
            })
        else:
            salts_seen[salt] = med

    return duplicates