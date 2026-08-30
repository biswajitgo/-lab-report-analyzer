import re
from core.normalize import normalize_test_name

# Match: <name> <value> <unit(optional)> <low> - <high>
ROW_RE = re.compile(
    r"(?P<name>[A-Za-z][A-Za-z0-9 ()/.\-]{2,}?)\s+"     # test name
    r"(?P<value>-?\d+(?:\.\d+)?)\s*"                    # value
    r"(?P<unit>[A-Za-zµ/%.\-]{0,12})?\s+"               # unit (optional)
    r"(?P<low>-?\d+(?:\.\d+)?)\s*[-–—]\s*(?P<high>-?\d+(?:\.\d+)?)",  # range
    flags=re.MULTILINE
)

SKIP_WORDS = (
    "PATIENT", "AGE", "SEX", "DATE", "REPORT", "LAB", "UHID", "BLOOD REPORT",
    "DIAGNOSTIC", "DIAGNOSTICS"
)

def parse_labs(text: str) -> list[dict]:
    if not text:
        return []

    # Normalize unicode dashes commonly produced by OCR
    t = text.replace("–", "-").replace("—", "-")

    labs: list[dict] = []
    seen = set()

    for m in ROW_RE.finditer(t):
        name = (m.group("name") or "").strip()
        if not name:
            continue

        # Skip headers/metadata lines
        name_u = name.upper()
        if any(w in name_u for w in SKIP_WORDS):
            continue

        try:
            value = float(m.group("value"))
            ref_low = float(m.group("low"))
            ref_high = float(m.group("high"))
        except Exception:
            continue

        # Skip invalid/date-like ranges (common OCR artifact)
        if ref_low >= ref_high:
            continue

        unit = (m.group("unit") or "").strip() or None
        name_norm = normalize_test_name(name)

        # Deduplicate
        key = (name_norm, value, ref_low, ref_high, unit)
        if key in seen:
            continue
        seen.add(key)

        labs.append({
            "test_name_raw": name,
            "test_name_norm": name_norm,
            "value": value,
            "unit": unit,
            "ref_low": ref_low,
            "ref_high": ref_high,
            "range": f"{ref_low} - {ref_high}",
            "status": "UNKNOWN",
            "source_line": m.group(0).strip(),
        })

    return labs