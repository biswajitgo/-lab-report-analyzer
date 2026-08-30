from rapidfuzz import process, fuzz
from core.knowledge import LAB_KB

def _abnormal_labs(labs: list[dict]) -> list[dict]:
    return [x for x in labs if x.get("status") in ("LOW", "HIGH")]

def _find_best_lab_match(labs: list[dict], user_text: str):
    """
    Try to match user question to one of the parsed test_name_norm values.
    """
    names = list({x.get("test_name_norm", "") for x in labs if x.get("test_name_norm")})
    if not names:
        return None
    match = process.extractOne(user_text.upper(), names, scorer=fuzz.token_sort_ratio)
    if match and match[1] >= 75:
        best_name = match[0]
        for x in labs:
            if x.get("test_name_norm") == best_name:
                return x
    return None

def _format_one_lab(lab: dict, diet: str, conditions: list[str]) -> str:
    name = lab.get("test_name_norm", "UNKNOWN TEST")
    value = lab.get("value")
    unit = lab.get("unit") or ""
    rr = lab.get("range") or ""
    status = lab.get("status")

    kb = LAB_KB.get(name)

    lines = []
    lines.append(f"### {name}")
    lines.append(f"- **Result:** {value} {unit}  (Ref: {rr}) → **{status}**")

    if kb:
        if status == "LOW":
            lines.append(f"- **What it may mean (general):** {kb.get('low_meaning','')}")
            causes = kb.get("low_causes", [])
        elif status == "HIGH":
            lines.append(f"- **What it may mean (general):** {kb.get('high_meaning','')}")
            causes = kb.get("high_causes", [])
        else:
            causes = []

        if causes:
            lines.append("- **Common possible causes (general):**")
            lines.extend([f"  - {c}" for c in causes])

        # Diet section
        lines.append("- **Diet ideas (India):**")
        if diet.lower().startswith("veg"):
            tips = kb.get("diet_veg", [])
        elif diet.lower().startswith("non"):
            tips = kb.get("diet_nonveg", [])
        else:  # eggetarian -> choose nonveg tips but you can tailor later
            tips = kb.get("diet_nonveg", [])

        lines.extend([f"  - {t}" for t in tips])

        # Lifestyle / next steps
        lifestyle = kb.get("lifestyle", [])
        if lifestyle:
            lines.append("- **General next steps:**")
            lines.extend([f"  - {t}" for t in lifestyle])

        # Warning signs
        warns = kb.get("when_to_seek_help", [])
        if warns:
            lines.append("- **When to seek medical help:**")
            lines.extend([f"  - {w}" for w in warns])

    else:
        lines.append("- I can flag this as outside range, but I don’t have a validated explanation for this test yet.")
        lines.append("- Consider discussing this result with a clinician.")

    # Optional: condition-aware note (simple)
    if conditions:
        lines.append(f"- **Note:** You selected conditions: {', '.join(conditions)}. Interpretation can depend on these.")

    return "\n".join(lines)

def generate_chat_reply(user_message: str, labs: list[dict], diet: str, conditions: list[str]) -> str:
    msg = (user_message or "").strip().lower()
    if not labs:
        return "Please upload and analyze a report first."

    abn = _abnormal_labs(labs)

    # Intent: summary/explain
    if any(k in msg for k in ["explain", "summary", "abnormal", "low", "high", "deficien"]):
        if not abn:
            return "All parsed values look within the given reference ranges. If you want, ask about any specific test."
        blocks = ["## Summary of abnormal results (general guidance)\n"]
        for lab in abn:
            blocks.append(_format_one_lab(lab, diet, conditions))
            blocks.append("---")
        blocks.append("**Reminder:** This is educational information, not a diagnosis. Please consult a clinician for medical decisions.")
        return "\n".join(blocks)

    # Intent: diet
    if "diet" in msg or "food" in msg or "eat" in msg:
        if not abn:
            return "No abnormal values detected from parsed results. If you want a general healthy diet plan, tell me your goal (weight loss, cholesterol, sugar, etc.)."
        blocks = [f"## Diet guidance based on your abnormal results ({diet})\n"]
        for lab in abn:
            name = lab.get("test_name_norm")
            kb = LAB_KB.get(name)
            if not kb:
                continue
            blocks.append(f"### {name} ({lab.get('status')})")
            tips = kb.get("diet_veg", []) if diet.lower().startswith("veg") else kb.get("diet_nonveg", [])
            blocks.extend([f"- {t}" for t in tips])
            blocks.append("")
        blocks.append("If you want, I can create a simple 1-day or 7-day Indian meal outline based on veg/non-veg preference.")
        return "\n".join(blocks)

    # Try specific test query
    matched = _find_best_lab_match(labs, user_message)
    if matched:
        return _format_one_lab(matched, diet, conditions) + "\n\n**Reminder:** Educational guidance only; consult a clinician."

    # Fallback
    return (
        "Ask me things like:\n"
        "- 'Explain my abnormal results'\n"
        "- 'Diet for low hemoglobin (veg)'\n"
        "- 'Why is Vitamin D low?'\n"
        "- 'What does high TSH mean?'\n"
    )