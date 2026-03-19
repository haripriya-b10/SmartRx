import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
csv_path = os.path.join(BASE_DIR, "database", "drug_interactions.csv")

interaction_db = pd.read_csv(csv_path)


def detect_drug_interactions(medicine_list, medicine_db):

    interactions_found = []

    salts = []

    for med in medicine_list:
        row = medicine_db[medicine_db["brand"].str.lower() == med.lower()]
        if not row.empty:
            salts.append(row.iloc[0]["salt"])

    for i in range(len(salts)):
        for j in range(i + 1, len(salts)):

            s1 = salts[i]
            s2 = salts[j]

            row = interaction_db[
                ((interaction_db["salt_1"] == s1) & (interaction_db["salt_2"] == s2)) |
                ((interaction_db["salt_1"] == s2) & (interaction_db["salt_2"] == s1))
            ]

            if not row.empty:

                interactions_found.append({
                    "salt_1": s1,
                    "salt_2": s2,
                    "interaction_level": row.iloc[0]["interaction"],
                    "warning": row.iloc[0]["warning"]
                })

    return interactions_found