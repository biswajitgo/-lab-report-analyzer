# app.py
import streamlit as st
import pandas as pd
from datetime import date
import altair as alt

from core.extract_text import extract_text_from_upload
from core.parse_labs import parse_labs
from core.interpret import add_status

# Step 4 (rule-based chatbot)
from core.chatbot import generate_chat_reply

# Step 6A (SQLite + trends)
from core.db import (
    init_db,
    save_report,
    list_reports,
    load_report,
    list_all_test_names,
    get_trend,
)

# Step 5 (RAG + optional OpenAI) - keep optional so app doesn't crash if not installed
AI_AVAILABLE = True
try:
    from core.chatbot_ai import generate_ai_reply
    from core.llm import has_openai_key
except Exception:
    AI_AVAILABLE = False
    def has_openai_key() -> bool:
        return False


st.set_page_config(page_title="AI Lab Report Analyzer", layout="wide")
init_db()


def init_state():
    if "raw_text" not in st.session_state:
        st.session_state.raw_text = ""
    if "method" not in st.session_state:
        st.session_state.method = ""
    if "labs" not in st.session_state:
        st.session_state.labs = None
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [
            {
                "role": "assistant",
                "content": (
                    "Upload and analyze a report, then ask:\n\n"
                    "- **Explain my abnormal results**\n"
                    "- **Diet suggestions**\n"
                    "- **Why is Vitamin D low?**\n\n"
                    "Note: This is educational, not a diagnosis."
                ),
            }
        ]


def analyze_report(uploaded_file):
    text, method = extract_text_from_upload(uploaded_file)
    labs = parse_labs(text)
    labs = add_status(labs)
    st.session_state.raw_text = text
    st.session_state.method = method
    st.session_state.labs = labs


def load_report_into_session(report_id: int):
    data = load_report(report_id)
    st.session_state.method = data["report"].get("method", "")
    st.session_state.raw_text = data["report"].get("raw_text", "")

    labs = []
    for o in data["observations"]:
        labs.append(
            {
                "test_name_raw": o.get("test_name_raw"),
                "test_name_norm": o.get("test_name_norm"),
                "value": o.get("value"),
                "unit": o.get("unit"),
                "ref_low": o.get("ref_low"),
                "ref_high": o.get("ref_high"),
                "range": o.get("range_text"),
                "status": o.get("status"),
                "source_line": o.get("source_line"),
            }
        )
    st.session_state.labs = labs

    # reset chat on load (optional but cleaner)
    st.session_state.chat_messages = [
        {
            "role": "assistant",
            "content": f"Loaded saved report #{report_id}. Ask: **Explain my abnormal results** or **Diet suggestions**.",
        }
    ]


def get_reply(prompt: str, diet: str, conditions: list[str], use_ai: bool) -> str:
    """
    IMPORTANT FIX:
    - Diet questions ALWAYS go to rule-based generator (stable + guaranteed diet output)
    - Other questions can go to AI (RAG+OpenAI) if enabled
    """
    labs = st.session_state.labs or []
    p = (prompt or "").lower()

    # Force diet to rule-based, even if AI mode is on
    if any(k in p for k in ["diet", "food", "meal", "eat", "menu", "plan"]):
        return generate_chat_reply(prompt, labs, diet, conditions)

    if use_ai and AI_AVAILABLE:
        return generate_ai_reply(prompt, labs, diet, conditions)

    return generate_chat_reply(prompt, labs, diet, conditions)


init_state()

# ---------------- Sidebar ----------------
st.sidebar.title("Settings")

diet = st.sidebar.selectbox("Diet preference", ["Veg", "Eggetarian", "Non-veg"])
conditions = st.sidebar.multiselect(
    "Known conditions (optional)", ["Diabetes", "Thyroid", "Kidney", "Pregnancy"]
)

use_ai = False
if AI_AVAILABLE:
    use_ai = st.sidebar.toggle("Use AI (RAG + optional OpenAI)", value=False)
    if use_ai:
        if has_openai_key():
            st.sidebar.success("OPENAI_API_KEY detected")
        else:
            st.sidebar.warning("No OPENAI_API_KEY. AI mode will be limited (no fluent LLM response).")
else:
    st.sidebar.caption("AI mode not available (Step 5 packages not installed).")

show_raw_text = st.sidebar.checkbox("Show extracted raw text (debug)", value=False)

st.sidebar.divider()
st.sidebar.subheader("Report History")

history = list_reports()
if history:
    labels = [f"#{r['id']} | {r['report_date']} | {r['filename']}" for r in history]
    pick_idx = st.sidebar.selectbox(
        "Select a saved report",
        options=list(range(len(history))),
        format_func=lambda i: labels[i],
    )
    if st.sidebar.button("Load selected report"):
        rid = int(history[pick_idx]["id"])
        load_report_into_session(rid)
        st.rerun()
else:
    st.sidebar.caption("No saved reports yet.")

st.sidebar.divider()
if st.sidebar.button("Clear chat"):
    st.session_state.chat_messages = [
        {
            "role": "assistant",
            "content": "Chat cleared. Ask: **Explain my abnormal results** or **Diet suggestions**.",
        }
    ]

# ---------------- Main UI ----------------
st.title("AI Lab Report Analyzer (India)")
st.caption("Educational use only. Not a medical diagnosis. Consult a clinician for medical decisions.")

uploaded = st.file_uploader(
    "Upload lab report (PDF / PNG / JPG)",
    type=["pdf", "png", "jpg", "jpeg"],
)

report_dt = st.date_input("Report date (for trends)", value=date.today())

col1, col2 = st.columns([1, 1])
with col1:
    analyze_clicked = st.button("Analyze", type="primary", disabled=(uploaded is None))
with col2:
    st.write("Tip: You can test using your generated `demo_report.png`.")

if analyze_clicked and uploaded is not None:
    with st.spinner("Extracting and parsing report..."):
        analyze_report(uploaded)

# Method info
if st.session_state.method:
    st.info(f"Extraction method used: **{st.session_state.method}**")

# Raw text debug
if show_raw_text and st.session_state.raw_text:
    st.subheader("Extracted Text (debug)")
    st.text_area("Raw text", st.session_state.raw_text, height=220)

# ---------------- Results Table ----------------
if st.session_state.labs is not None:
    labs = st.session_state.labs
    if not labs:
        st.error("No lab rows parsed. Try a clearer image/PDF or improve parsing rules.")
    else:
        df = pd.DataFrame(labs)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total parsed", len(df))
        c2.metric("Low", int((df["status"] == "LOW").sum()))
        c3.metric("High", int((df["status"] == "HIGH").sum()))
        c4.metric("Normal", int((df["status"] == "NORMAL").sum()))

        st.subheader("Parsed Lab Table")
        only_abnormal = st.checkbox("Show only abnormal (LOW/HIGH)", value=True)
        view = df[df["status"].isin(["LOW", "HIGH"])].copy() if only_abnormal else df.copy()

        display_cols = ["test_name_norm", "value", "unit", "range", "status"]
        st.dataframe(view[display_cols], use_container_width=True)

        csv_bytes = view[display_cols].to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download CSV (current view)",
            data=csv_bytes,
            file_name="parsed_labs.csv",
            mime="text/csv",
        )

        with st.expander("Parsed rows (with source line)"):
            extra_cols = [
                "test_name_raw",
                "test_name_norm",
                "value",
                "unit",
                "range",
                "status",
                "source_line",
            ]
            st.dataframe(df[extra_cols], use_container_width=True)

        # ---------------- Save to DB ----------------
        st.divider()
        st.subheader("Save to History (SQLite)")

        if uploaded is None:
            st.caption("To save a *new* analysis, upload a file and click Analyze first.")
        else:
            if st.button("Save this analyzed report to database"):
                rid = save_report(
                    filename=uploaded.name,
                    method=st.session_state.method,
                    report_date=report_dt.isoformat(),
                    diet=diet,
                    conditions=conditions,
                    raw_text=st.session_state.raw_text,
                    labs=st.session_state.labs,
                )
                st.success(f"Saved report. report_id = {rid}")

# ---------------- Trends ----------------
st.divider()
st.subheader("Trends (from saved reports)")

all_tests = list_all_test_names()
if not all_tests:
    st.caption("No saved data for trends yet. Save at least 2 reports.")
else:
    default_tests = [t for t in ["HEMOGLOBIN", "VITAMIN D", "LDL CHOLESTEROL"] if t in all_tests]
    selected_tests = st.multiselect(
        "Select tests to plot",
        options=all_tests,
        default=default_tests,
    )

    for tname in selected_tests:
        trend = get_trend(tname)
        if len(trend) < 2:
            st.caption(f"{tname}: need at least 2 saved reports to show a trend.")
            continue

        df_tr = pd.DataFrame(trend)
        df_tr["report_date"] = pd.to_datetime(df_tr["report_date"], errors="coerce")

        st.markdown(f"### {tname}")

        unit = ""
        if df_tr["unit"].notna().any():
            unit = df_tr["unit"].dropna().iloc[0] or ""

        chart = (
            alt.Chart(df_tr)
            .mark_line(point=True)
            .encode(
                x=alt.X("report_date:T", title="Report Date"),
                y=alt.Y("value:Q", title=f"Value ({unit})"),
                tooltip=["report_date:T", "value:Q", "unit:N", "status:N"],
            )
            .properties(height=220)
        )
        st.altair_chart(chart, use_container_width=True)

# ---------------- Chatbot ----------------
st.divider()
st.subheader("Chatbot — Explain report + diet tips")

if st.session_state.labs is None:
    st.warning("Upload and click **Analyze** (or load a saved report) to enable report-based chat.")
else:
    # Quick action buttons
    qa1, qa2, qa3 = st.columns(3)

    if qa1.button("Explain abnormal results"):
        user_msg = "Explain my abnormal results"
        st.session_state.chat_messages.append({"role": "user", "content": user_msg})
        reply = get_reply(user_msg, diet, conditions, use_ai)
        st.session_state.chat_messages.append({"role": "assistant", "content": reply})

    if qa2.button("Diet suggestions"):
        user_msg = "Diet suggestions for my abnormal results"
        st.session_state.chat_messages.append({"role": "user", "content": user_msg})
        reply = get_reply(user_msg, diet, conditions, use_ai)
        st.session_state.chat_messages.append({"role": "assistant", "content": reply})

    if qa3.button("What to re-test?"):
        user_msg = "What follow-up tests should I discuss with a doctor based on these results?"
        st.session_state.chat_messages.append({"role": "user", "content": user_msg})
        reply = get_reply(user_msg, diet, conditions, use_ai)
        st.session_state.chat_messages.append({"role": "assistant", "content": reply})

# Render chat history
for m in st.session_state.chat_messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

prompt = st.chat_input("Ask about your report (e.g., 'diet for hemoglobin', 'why is vitamin d low?')")
if prompt:
    st.session_state.chat_messages.append({"role": "user", "content": prompt})
    reply = get_reply(prompt, diet, conditions, use_ai)
    st.session_state.chat_messages.append({"role": "assistant", "content": reply})
    st.rerun()