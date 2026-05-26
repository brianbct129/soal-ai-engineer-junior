from __future__ import annotations

import os


def twist_null_isi_enabled() -> bool:
    value = os.getenv("SOP_TWIST_NULL_ISI", "")
    return value.strip().lower() in {"1", "true", "yes", "on"}
