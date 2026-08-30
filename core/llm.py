# core/llm.py (small)
import os
from openai import OpenAI

try:
    from dotenv import load_dotenv
    load_dotenv()  # loads .env from project root
except Exception:
    pass

def _secret(key: str) -> str:
    try:
        import streamlit as st
        return str(st.secrets.get(key, "")).strip()
    except Exception:
        return ""

def get_key() -> str:
    return os.getenv("OPENAI_API_KEY", "").strip() or _secret("OPENAI_API_KEY")

def has_openai_key() -> bool:
    return bool(get_key())

def openai_chat(system: str, user: str, model: str = "gpt-4o-mini") -> str:
    key = get_key()
    if not key:
        raise RuntimeError("OPENAI_API_KEY not found (.env / env var / Streamlit secrets).")
    client = OpenAI(api_key=key)
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": user}],
        temperature=0.2,
    )
    return (r.choices[0].message.content or "").strip()