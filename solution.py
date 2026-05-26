from __future__ import annotations

import json

from app.data import RAW_DB_DATA
from app.preprocess import preprocess_db_data


def main() -> None:
    result = preprocess_db_data(RAW_DB_DATA)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
