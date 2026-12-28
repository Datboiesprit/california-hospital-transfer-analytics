import pandas as pd
from fetch_hospitals import clean


def make_rows():
    """Three fake CMS rows: one normal, one unrated, one duplicate of the first."""
    base = {
        "facility_id": "050001", "facility_name": "SCRIPPS MERCY", "address": "1 Main St",
        "citytown": "SAN DIEGO", "state": "CA", "zip_code": "92103",
        "countyparish": "SAN DIEGO", "hospital_type": "Acute Care Hospitals",
        "hospital_ownership": "Voluntary non-profit", "emergency_services": "Yes",
        "hospital_overall_rating": "4",
    }
    unrated = {**base, "facility_id": "050002", "emergency_services": "No",
               "hospital_overall_rating": "Not Available"}
    return [base, unrated, dict(base)]


def test_clean_removes_duplicate_hospitals():
    df = clean(make_rows(), state="CA")
    assert len(df) == 2


def test_clean_keeps_leading_zeros_in_ids():
    df = clean(make_rows(), state="CA")
    assert df["hospital_id"].iloc[0] == "050001"