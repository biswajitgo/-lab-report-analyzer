import os
import sqlite3
import json
from datetime import datetime
from typing import Optional, List, Dict, Any

DB_PATH = os.path.join("data", "app.db")


def get_conn():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        analyzed_at TEXT,
        report_date TEXT,
        method TEXT,
        diet TEXT,
        conditions_json TEXT,
        raw_text TEXT
    );
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS observations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        report_id INTEGER,
        test_name_raw TEXT,
        test_name_norm TEXT,
        value REAL,
        unit TEXT,
        ref_low REAL,
        ref_high REAL,
        range_text TEXT,
        status TEXT,
        source_line TEXT,
        FOREIGN KEY(report_id) REFERENCES reports(id)
    );
    """)

    # Helpful index for trend queries
    cur.execute("""
    CREATE INDEX IF NOT EXISTS idx_obs_test_norm ON observations(test_name_norm);
    """)

    conn.commit()
    conn.close()


def save_report(
    filename: str,
    method: str,
    report_date: str,
    diet: str,
    conditions: List[str],
    raw_text: str,
    labs: List[Dict[str, Any]],
) -> int:
    """
    Saves report + observations. Returns report_id.
    """
    conn = get_conn()
    cur = conn.cursor()

    analyzed_at = datetime.utcnow().isoformat(timespec="seconds")

    cur.execute(
        """
        INSERT INTO reports (filename, analyzed_at, report_date, method, diet, conditions_json, raw_text)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            filename,
            analyzed_at,
            report_date,
            method,
            diet,
            json.dumps(conditions or []),
            raw_text or "",
        ),
    )
    report_id = cur.lastrowid

    obs_rows = []
    for x in labs:
        obs_rows.append((
            report_id,
            x.get("test_name_raw"),
            x.get("test_name_norm"),
            x.get("value"),
            x.get("unit"),
            x.get("ref_low"),
            x.get("ref_high"),
            x.get("range"),
            x.get("status"),
            x.get("source_line"),
        ))

    cur.executemany(
        """
        INSERT INTO observations (
            report_id, test_name_raw, test_name_norm, value, unit, ref_low, ref_high, range_text, status, source_line
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        obs_rows
    )

    conn.commit()
    conn.close()
    return int(report_id)


def list_reports() -> List[dict]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, filename, report_date, analyzed_at, method, diet, conditions_json
        FROM reports
        ORDER BY report_date DESC, id DESC
    """)
    rows = cur.fetchall()
    conn.close()

    out = []
    for r in rows:
        out.append({
            "id": r["id"],
            "filename": r["filename"],
            "report_date": r["report_date"],
            "analyzed_at": r["analyzed_at"],
            "method": r["method"],
            "diet": r["diet"],
            "conditions": json.loads(r["conditions_json"] or "[]"),
        })
    return out


def load_report(report_id: int) -> dict:
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("SELECT * FROM reports WHERE id = ?", (report_id,))
    rep = cur.fetchone()
    if not rep:
        conn.close()
        raise ValueError("Report not found")

    cur.execute("SELECT * FROM observations WHERE report_id = ? ORDER BY id ASC", (report_id,))
    obs = cur.fetchall()
    conn.close()

    return {
        "report": dict(rep),
        "observations": [dict(o) for o in obs],
    }


def list_all_test_names() -> List[str]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT DISTINCT test_name_norm FROM observations WHERE test_name_norm IS NOT NULL AND test_name_norm != ''")
    names = sorted([r[0] for r in cur.fetchall()])
    conn.close()
    return names


def get_trend(test_name_norm: str) -> List[dict]:
    """
    Returns list of {report_date, value, unit, status} sorted by date.
    """
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT r.report_date, o.value, o.unit, o.status
        FROM observations o
        JOIN reports r ON r.id = o.report_id
        WHERE o.test_name_norm = ?
        ORDER BY r.report_date ASC, r.id ASC
    """, (test_name_norm,))
    rows = cur.fetchall()
    conn.close()
    return [dict(x) for x in rows]