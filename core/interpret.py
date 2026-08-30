def compute_status(value: float, ref_low: float, ref_high: float) -> str:
    if value is None or ref_low is None or ref_high is None:
        return "UNKNOWN"
    if value < ref_low:
        return "LOW"
    if value > ref_high:
        return "HIGH"
    return "NORMAL"

def add_status(labs: list[dict]) -> list[dict]:
    for row in labs:
        row["status"] = compute_status(row.get("value"), row.get("ref_low"), row.get("ref_high"))
    return labs