from __future__ import annotations

import json
from typing import Any


def preprocess_db_data(
    data: list[dict[str, Any]]
) -> list[dict[str, Any]]:

    cleaned_data = []

    for row in data:
        try:
            # Parse JSON string
            payload = json.loads(
                row.get("json_payload", "{}")
            )

        except json.JSONDecodeError:
            # Skip data korup
            continue

        # Ambil isi dokumen
        isi = payload.get("Isi")

        # Buang jika null / None
        if isi is None:
            continue

        # Bersihkan whitespace kategori
        kategori = payload.get(
            "SOP_Kategori",
            ""
        ).strip()

        cleaned_data.append({
            "id": row.get("id"),
            "user": payload.get("user"),
            "SOP_Kategori": kategori,
            "Isi": isi,

            # List comprehension
            "word_count": len(
                [word for word in isi.split()]
            )
        })

    return cleaned_data