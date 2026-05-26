from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.config import twist_null_isi_enabled
from app.main import app


def test_tanya_chatbot_ok() -> None:
    if twist_null_isi_enabled():
        pytest.skip("Baseline behavior is skipped when SOP_TWIST_NULL_ISI is enabled.")

    client = TestClient(app)
    resp = client.post("/tanya-chatbot", json={"pertanyaan": "Berapa hari cuti setahun?"})

    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body.get("jawaban"), str)


def test_tanya_chatbot_rejects_whitespace_question() -> None:
    if twist_null_isi_enabled():
        pytest.skip("Baseline behavior is skipped when SOP_TWIST_NULL_ISI is enabled.")

    client = TestClient(app)
    resp = client.post("/tanya-chatbot", json={"pertanyaan": "   "})
    assert resp.status_code == 400
