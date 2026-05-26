from __future__ import annotations

from pydantic import BaseModel, Field


class TanyaRequest(BaseModel):
    pertanyaan: str = Field(min_length=1)


class TanyaResponse(BaseModel):
    jawaban: str
