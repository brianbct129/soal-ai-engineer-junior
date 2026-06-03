from __future__ import annotations

import json
from typing import Any

from app.data import RAW_DB_DATA
from app.preprocess import preprocess_db_data

def preprocess_db_data(
    data: list[dict[str, Any]]
) -> list[dict[str, Any]]:

    cleaned_data = []

    for row in data:
        try:
            payload = json.loads(
                row.get("json_payload", "{}")
            )

        except json.JSONDecodeError:
            continue

        kategori = payload.get(
            "SOP_Kategori", ""
        ).strip()

        isi = payload.get("Isi")

        # Jika null / "null" / kosong
        if (
            isi is None
            or str(isi).lower() == "null"
            or str(isi).strip() == ""
        ):
            isi = "dokumen dalam review"

        cleaned_row = {
            "id": row.get("id"),
            "user": payload.get("user"),
            "SOP_Kategori": kategori,
            "Isi": isi,
            "word_count": len(
                [word for word in isi.split()]
            )
        }

        cleaned_data.append(cleaned_row)

    return cleaned_data


def main() -> None:
    result = preprocess_db_data(RAW_DB_DATA)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
