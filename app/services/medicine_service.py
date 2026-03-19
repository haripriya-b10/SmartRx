import pandas as pd
from rapidfuzz import process

# load medicine database
med_db = pd.read_csv("app/database/medicines.csv")

medicine_list = med_db["brand"].tolist()

def extract_medicines(text_list):

    detected = []

    for word in text_list:

        match = process.extractOne(word, medicine_list)

        if match and match[1] > 70:   # similarity threshold
            detected.append(match[0])

    return list(set(detected))