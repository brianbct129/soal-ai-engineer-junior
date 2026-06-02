from __future__ import annotations
import json

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.schemas import TanyaRequest, TanyaResponse
from app.preprocess import preprocess_db_data

app = FastAPI(title="SOP Chatbot API", version="0.1.0")

from pydantic import BaseModel, field_validator


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


@app.post("/tanya-chatbot", response_model=TanyaResponse)
async def tanya_chatbot(req: TanyaRequest) -> TanyaResponse:
    if not req.pertanyaan.strip():
        raise HTTPException(
            status_code=400,
            detail="Pertanyaan tidak boleh kosong atau hanya whitespace"
        )

    with open('raw_db.json', 'r') as f:
        raw_db_data = json.load(f)
    cleaned_data = preprocess_db_data(raw_db_data)

    konteks = "\n\n".join(
        item["Isi"]
        for item in cleaned_data
        if item.get("Isi")
    )

    return TanyaResponse(
        jawaban=konteks
    )

    raise HTTPException(status_code=501, detail="Not implemented")
