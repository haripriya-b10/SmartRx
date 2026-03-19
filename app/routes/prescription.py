from fastapi import APIRouter, UploadFile, File
from app.services.ocr_service import extract_text
from app.services.medicine_service import extract_medicines
from app.services.cost_optimizer import find_cheaper_alternatives
from app.services.duplicate_checker import check_duplicates
from app.services.pharmacy_optimizer import find_best_pharmacy
from app.services.location_service import find_nearest_pharmacy
from app.services.unnecessary_checker import detect_unnecessary_medicines
from app.services.interaction_checker import detect_drug_interactions
import pandas as pd

router = APIRouter()


@router.post("/upload-prescription")
async def upload_prescription(
    file: UploadFile = File(...),
    user_lat: float = 13.0827,
    user_lon: float = 80.2707
):

    contents = await file.read()

    text = extract_text(contents)

    medicines = extract_medicines(text)

    cost_analysis = find_cheaper_alternatives(medicines)

    duplicate_warnings = check_duplicates(medicines)

    pharmacy_recommendation = find_best_pharmacy(medicines)

    nearest_pharmacy = find_nearest_pharmacy(user_lat, user_lon)

    unnecessary_warnings = detect_unnecessary_medicines(medicines)

    medicine_db = pd.read_csv("app/database/medicines.csv")

    interaction_warnings = detect_drug_interactions(medicines, medicine_db)

    return {
        "detected_medicines": medicines,
        "cost_analysis": cost_analysis,
        "duplicate_warnings": duplicate_warnings,
        "unnecessary_medicine_warnings": unnecessary_warnings,
        "drug_interactions": interaction_warnings,
        "pharmacy_recommendation": pharmacy_recommendation,
        "nearest_pharmacy": nearest_pharmacy
    }