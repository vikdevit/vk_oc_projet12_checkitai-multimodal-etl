"""Centralized encrypted database connection using SQLCipher."""

import os
import re
from pathlib import Path

from dotenv import load_dotenv
from sqlcipher3 import dbapi2 as sqlite


PROJECT_ROOT = Path(__file__).resolve().parents[3]
load_dotenv(PROJECT_ROOT / ".env")


def connect_database(database_path: Path, *, readonly: bool = False):
    """Open an encrypted SQLCipher database."""
    key = os.getenv("SQLCIPHER_KEY", "")

    if not re.fullmatch(r"[0-9a-fA-F]{64}", key):
        raise RuntimeError(
            "SQLCIPHER_KEY is missing or has an invalid format."
        )

    database_path = Path(database_path).resolve()

    if readonly:
        if not database_path.is_file():
            raise FileNotFoundError(database_path)

        uri = f"file:{database_path.as_posix()}?mode=ro"
        connection = sqlite.connect(uri, uri=True)
    else:
        database_path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite.connect(database_path)

    try:
        connection.execute(f"PRAGMA key = \"x'{key}'\"")
        connection.execute("SELECT count(*) FROM sqlite_master").fetchone()
        connection.execute("PRAGMA foreign_keys = ON")
        return connection
    except Exception:
        connection.close()
        raise
