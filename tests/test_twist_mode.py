from __future__ import annotations

import pytest

from app.config import twist_null_isi_enabled
from app.preprocess import preprocess_db_data


@pytest.mark.skipif(not twist_null_isi_enabled(), reason="Enable twist by setting SOP_TWIST_NULL_ISI=1")
def test_twist_null_isi_is_replaced_and_counted() -> None:
    raw_db_data = [
        {"id": 103, "json_payload": '{"user": "Andi", "SOP_Kategori": "Resign", "Isi": null}'},
        {"id": 104, "json_payload": "KORUP_DATA_BUKAN_JSON_AA123"},
    ]

    cleaned = preprocess_db_data(raw_db_data)
    assert len(cleaned) == 1
    assert cleaned[0]["id"] == 103
    assert cleaned[0]["Isi"] == "DOKUMEN DALAM REVIEW"
    assert cleaned[0]["word_count"] == 3
