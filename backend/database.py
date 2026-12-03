import os
import sqlite3
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "biogrow.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS calculation_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            crop TEXT NOT NULL,
            fertilizer TEXT NOT NULL,
            land_area REAL NOT NULL,
            land_unit TEXT NOT NULL,
            area_hectares REAL NOT NULL,
            dose_per_hectare REAL,
            required_quantity_kg REAL,
            status TEXT NOT NULL,
            notes TEXT,
            is_sample INTEGER NOT NULL DEFAULT 0
        )
        """
    )

    # Seed sample demonstration rows only when table is empty
    count = cursor.execute("SELECT COUNT(*) FROM calculation_history").fetchone()[0]
    if count == 0:
        sample_rows = [
            (
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Rice",
                "Azospirillum",
                2.5,
                "Acres",
                round(2.5 * 0.40468564224, 4),
                2.0,
                round(2.5 * 0.40468564224 * 2.0, 2),
                "calculated",
                "Sample demonstration calculation (TNAU standard: 2.0 kg/ha)",
                1,
            ),
            (
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Wheat",
                "Azotobacter",
                1.0,
                "Hectares",
                1.0,
                2.5,
                2.5,
                "calculated",
                "Sample demonstration calculation (ICAR-NCOF standard: 2.5 kg/ha)",
                1,
            ),
            (
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Tomato",
                "PSB",
                50.0,
                "Cents",
                round(50.0 * 0.0040468564224, 4),
                2.0,
                round(50.0 * 0.0040468564224 * 2.0, 3),
                "calculated",
                "Sample demonstration calculation (TNAU standard: 2.0 kg/ha)",
                1,
            ),
        ]
        cursor.executemany(
            """
            INSERT INTO calculation_history (
                created_at, crop, fertilizer, land_area, land_unit,
                area_hectares, dose_per_hectare, required_quantity_kg,
                status, notes, is_sample
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            sample_rows,
        )

    conn.commit()
    conn.close()


def add_history_entry(entry: dict) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO calculation_history (
            created_at, crop, fertilizer, land_area, land_unit,
            area_hectares, dose_per_hectare, required_quantity_kg,
            status, notes, is_sample
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
        """,
        (
            entry["created_at"],
            entry["crop"],
            entry["fertilizer"],
            entry["land_area"],
            entry["land_unit"],
            entry["area_hectares"],
            entry.get("dose_per_hectare"),
            entry.get("required_quantity_kg"),
            entry["status"],
            entry.get("notes", ""),
        ),
    )
    row_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return row_id


def get_history():
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM calculation_history ORDER BY id DESC LIMIT 50"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def delete_history_entry(entry_id: int) -> bool:
    conn = get_connection()
    cursor = conn.execute("DELETE FROM calculation_history WHERE id = ?", (entry_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted


def clear_history():
    conn = get_connection()
    conn.execute("DELETE FROM calculation_history")
    conn.commit()
    conn.close()
