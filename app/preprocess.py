from __future__ import annotations

import json
from typing import Any


def preprocess_db_data(data: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    Implementasikan sesuai instruksi pada README:
    - Parse json_payload (handle data korup tanpa crash)
    - Strip whitespace di SOP_Kategori
    - Buang record dengan Isi = None
    - Tambahkan word_count (pakai list comprehension)
    """

    results = []

    for row in data:
        try:
            payload = json.loads(row["json_payload"])

            if "SOP_Kategori" in payload:
                payload["SOP_Kategori"] = payload["SOP_Kategori"].strip()

            if payload.get("Isi") is None:
                continue

            payload["word_count"] = len(payload["Isi"].split())

            results.append({
                "id": row["id"],
                **payload
            })

        except json.JSONDecodeError:
            print(f"Skip id {row['id']} karena JSON tidak valid")

    return results

    raise NotImplementedError

if __name__ == "__main__":
    preprocessed_data = preprocess_db_data([])
    print(preprocessed_data)