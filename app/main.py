from __future__ import annotations

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.schemas import TanyaRequest, TanyaResponse
from app.data import RAW_DB_DATA
from app.preprocess import preprocess_db_data

app = FastAPI(title="SOP Chatbot API", version="0.1.0")


@app.exception_handler(Exception)
async def unhandled_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error"}
)


@app.post("/tanya-chatbot", response_model=TanyaResponse)
async def tanya_chatbot(req: TanyaRequest) -> TanyaResponse:

    # Data hasil preprocessing
    cleaned_data = preprocess_db_data(RAW_DB_DATA)

    # Gabungkan semua isi SOP jadi konteks
    konteks = "\n".join(
        item["Isi"] for item in cleaned_data
    )

    # System prompt
    system_prompt = f"""
Anda adalah AI Chatbot SOP perusahaan.

ATURAN:
1. Jawab HANYA berdasarkan konteks SOP.
2. Jangan membuat informasi baru.
3. Jika jawaban tidak ditemukan, jawab:
"Informasi tidak tersedia dalam SOP."

KONTEKS SOP:
{konteks}
"""

    # Pseudo-code pemanggilan AI model
    pseudo_ai_response = f"""
response = llm.chat(
    system=system_prompt,
    user="{req.pertanyaan}"
)
"""

    return TanyaResponse(
        jawaban=(
            "Jawaban dihasilkan "
            "berdasarkan konteks SOP."
        )
    )