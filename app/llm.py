from __future__ import annotations


def generate_answer(*, system_prompt: str, user_prompt: str) -> str:
    if not system_prompt.strip() or not user_prompt.strip():
        return "Maaf, saya tidak punya cukup informasi."
    return "Hasil dari AI berdasarkan prompt sistem dan konteks yang diberikan."
