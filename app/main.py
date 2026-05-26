from __future__ import annotations

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.schemas import TanyaRequest, TanyaResponse

app = FastAPI(title="SOP Chatbot API", version="0.1.0")


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


@app.post("/tanya-chatbot", response_model=TanyaResponse)
async def tanya_chatbot(req: TanyaRequest) -> TanyaResponse:
    raise HTTPException(status_code=501, detail="Not implemented")
