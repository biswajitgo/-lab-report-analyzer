import re
from rapidfuzz import process, fuzz

# Small starter catalog (you can keep expanding)
CANONICAL_TESTS = [
    "HEMOGLOBIN",
    "VITAMIN D",
    "VITAMIN B12",
    "TSH",
    "FASTING GLUCOSE",
    "TOTAL CHOLESTEROL",
    "LDL CHOLESTEROL",
    "HDL CHOLESTEROL",
    "TRIGLYCERIDES",
]

ALIASES = {
    "HGB": "HEMOGLOBIN",
    "HB": "HEMOGLOBIN",
    "25 OH VITAMIN D": "VITAMIN D",
    "VITAMIN D 25 OH": "VITAMIN D",
    "VIT D": "VITAMIN D",
    "B12": "VITAMIN B12",
    "TC": "TOTAL CHOLESTEROL",
}

def clean_name(name: str) -> str:
    s = name.upper().strip()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[^A-Z0-9() \-./]", "", s)
    return s

def normalize_test_name(raw_name: str) -> str:
    """
    Returns a normalized name. For unknown tests it returns cleaned raw name.
    """
    cleaned = clean_name(raw_name)

    # exact alias match
    if cleaned in ALIASES:
        return ALIASES[cleaned]

    # try fuzzy match to canonical list
    match = process.extractOne(cleaned, CANONICAL_TESTS, scorer=fuzz.token_sort_ratio)
    if match and match[1] >= 88:
        return match[0]

    return cleaned