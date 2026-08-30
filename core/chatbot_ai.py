from core.rag import retrieve_context
from core.llm import has_openai_key, openai_chat

def format_abnormal_facts(labs: list[dict]) -> str:
    abn = [x for x in labs if x.get("status") in ("LOW", "HIGH")]
    if not abn:
        return "No abnormal labs detected from parsed results."
    lines = []
    for x in abn:
        lines.append(
            f"- {x.get('test_name_norm')}: {x.get('value')} {x.get('unit') or ''} "
            f"(Ref {x.get('range')}) => {x.get('status')}"
        )
    return "\n".join(lines)

def generate_ai_reply(user_message: str, labs: list[dict], diet: str, conditions: list[str]) -> str:
    if not labs:
        return "Please upload and analyze a report first."

    facts = format_abnormal_facts(labs)
    names = ", ".join(sorted({x.get("test_name_norm","") for x in labs if x.get("test_name_norm")}))

    query = f"{user_message}\nRelevant tests: {names}\nDiet: {diet}\n"
    ctx = retrieve_context(query, k=4)

    context_text = "\n\n".join([f"[Source: {c['source']}]\n{c['text']}" for c in ctx])

    # If no OpenAI key, return grounded non-LLM response
    if not has_openai_key():
        return (
            "## Extracted abnormal results\n"
            f"{facts}\n\n"
            "## Knowledge base (retrieved)\n"
            f"{context_text}\n\n"
            "If you set OPENAI_API_KEY, I can generate a cleaner explanation + diet plan using this context."
        )

    system = (
        "You are a lab report explanation assistant for Indian audience.\n"
        "Rules:\n"
        "1) Use ONLY the provided extracted lab facts for values (do not invent numbers).\n"
        "2) Use the provided KB context for explanations/diet. If not present, say you are not sure.\n"
        "3) Do not diagnose; say 'possible causes' and suggest clinician consultation.\n"
        "4) Provide diet tips respecting veg/non-veg preference.\n"
        "5) Be concise and structured.\n"
    )

    user = (
        f"User question: {user_message}\n\n"
        f"Diet preference: {diet}\n"
        f"Known conditions: {', '.join(conditions) if conditions else 'None provided'}\n\n"
        f"Extracted abnormal facts:\n{facts}\n\n"
        f"KB context:\n{context_text}\n"
    )

    return openai_chat(system=system, user=user)