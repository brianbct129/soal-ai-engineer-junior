from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_raw_db_data(path: str | Path | None = None) -> list[dict[str, Any]]:
    file_path = Path(path) if path is not None else Path(__file__).resolve().parents[1] / "raw_db.json"
    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("raw_db.json must contain a JSON array")

    return data


try:
    RAW_DB_DATA = load_raw_db_data()
except Exception:
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_raw_db_data(path: str | Path | None = None) -> list[dict[str, Any]]:
    file_path = Path(path) if path is not None else Path(__file__).resolve().parents[1] / "raw_db.json"
    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("raw_db.json harus berisi JSON array (list).")

    return data


try:
    RAW_DB_DATA = load_raw_db_data()
except Exception:
    RAW_DB_DATA = [
        {
            "id": 101,
            "json_payload": '{"user": "Budi", "SOP_Kategori": "Cuti", "Isi": "Karyawan berhak cuti 12 hari setahun."}',
        },
        {
            "id": 102,
            "json_payload": '{"user": "Siti", "SOP_Kategori": "  Lembur ", "Isi": "Lembur akhir pekan dibayar 2x lipat."}',
        },
        {"id": 103, "json_payload": '{"user": "Andi", "SOP_Kategori": "Resign", "Isi": null}'},
        {"id": 104, "json_payload": "KORUP_DATA_BUKAN_JSON_AA123"},
    ]
