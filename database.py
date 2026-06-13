"""VaultX - Database Layer

Step 1 implementation (Master Password):
- Creates a SQLite table to store the master password hash & salt.
- Detects first launch (no master password stored).
- Provides functions to set/verfy the master password.

Security notes (educational / internship-ready):
- Uses PBKDF2-HMAC-SHA256 with a per-user random salt.
- Does not store plaintext passwords.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Database:
    """SQLite-backed data access layer for VaultX (Step 1: master password)."""

    db_path: str = "passwords.db"

    # ---- SQLite primitives ----
    def connect(self) -> sqlite3.Connection:
        """Create a SQLite connection.

        The connection is configured to return rows as dictionaries.
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    # ---- Master password schema ----
    def ensure_master_table(self) -> None:
        """Create the master_passwords table if it doesn't exist."""
        with self.connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS master_passwords (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    salt BLOB NOT NULL,
                    password_hash BLOB NOT NULL,
                    created_at TEXT NOT NULL
                );
                """
            )
            conn.commit()

    def is_master_set(self) -> bool:
        """Return True if a master password is already stored."""
        with self.connect() as conn:
            cur = conn.execute("SELECT id FROM master_passwords LIMIT 1;")
            row = cur.fetchone()
            return row is not None

    # ---- Master password logic ----
    def _hash_master_password(self, password: str, salt: bytes, iterations: int = 200_000) -> bytes:
        """Derive a secure hash for the given master password.

        Uses PBKDF2-HMAC-SHA256.
        """
        dk = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            iterations,
        )
        return dk

    def set_master_password(self, password: str) -> None:
        """Persist the master password for first launch.

        For simplicity in Step 1, this will refuse to overwrite if a master password exists.
        """
        if self.is_master_set():
            raise RuntimeError("Master password is already set.")

        salt = os.urandom(16)
        password_hash = self._hash_master_password(password=password, salt=salt)
        created_at = datetime.now(timezone.utc).isoformat()

        with self.connect() as conn:
            conn.execute(
                """
                INSERT INTO master_passwords (salt, password_hash, created_at)
                VALUES (?, ?, ?);
                """,
                (salt, password_hash, created_at),
            )
            conn.commit()

    def verify_master_password(self, password: str) -> bool:
        """Verify the provided master password against stored hash.

        Returns:
            True if password matches, otherwise False.
        """
        with self.connect() as conn:
            cur = conn.execute(
                "SELECT salt, password_hash FROM master_passwords ORDER BY id DESC LIMIT 1;"
            )
            row = cur.fetchone()
            if row is None:
                return False

            salt = row["salt"]
            expected_hash = row["password_hash"]
            actual_hash = self._hash_master_password(password=password, salt=salt)

            return hmac.compare_digest(actual_hash, expected_hash)


