from __future__ import annotations

import pytest

from app.config import twist_null_isi_enabled
from app.preprocess import preprocess_db_data


def test_preprocess_db_data_filters_and_normalizes() -> None:
    if twist_null_isi_enabled():
        pytest.skip("Baseline behavior is skipped when SOP_TWIST_NULL_ISI is enabled.")

    raw_db_data = [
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
    cleaned = preprocess_db_data(raw_db_data)

    assert len(cleaned) == 2
    assert {item["id"] for item in cleaned} == {101, 102}

    item_by_id = {item["id"]: item for item in cleaned}
    assert item_by_id[102]["SOP_Kategori"] == "Lembur"

    assert all(item["Isi"] is not None for item in cleaned)
    assert item_by_id[101]["word_count"] == 6
    assert item_by_id[102]["word_count"] == 6
