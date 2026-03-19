import pandas as pd
import os
import math

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
csv_path = os.path.join(BASE_DIR, "database", "pharmacies.csv")

pharmacy_locations = pd.read_csv(csv_path)


def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371

    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat/2) ** 2 +
        math.cos(math.radians(lat1)) *
        math.cos(math.radians(lat2)) *
        math.sin(dlon/2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

    return R * c


def find_nearest_pharmacy(user_lat, user_lon):

    distances = []

    for _, row in pharmacy_locations.iterrows():

        dist = calculate_distance(
            user_lat,
            user_lon,
            row["latitude"],
            row["longitude"]
        )

        distances.append({
            "pharmacy": row["pharmacy"],
            "distance_km": round(dist, 2)
        })

    distances.sort(key=lambda x: x["distance_km"])

    return distances[0]