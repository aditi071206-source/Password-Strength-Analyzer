
import sqlite3
import hashlib
import secrets
import hmac

from pathlib import Path

# Database location
DATABASE = (
    Path(__file__).resolve().parent
    / "password_history.db"
)

ITERATIONS = 300000

# Create database and table
def initialize_database():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            salt TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

# Generate salted password hash
def hash_password(password, salt):

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    return password_hash.hex()

# Check previous password history
def is_password_reused(password):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute(
        "SELECT salt, password_hash FROM password_history"
    )

    records = cursor.fetchall()

    connection.close()

    for stored_salt, stored_hash in records:

        salt = bytes.fromhex(stored_salt)

        new_hash = hash_password(password, salt)

        if hmac.compare_digest(
            new_hash,
            stored_hash
        ):
            return True

    return False

# Save a password hash
def save_password(password):

    if is_password_reused(password):
        return False

    salt = secrets.token_bytes(16)

    password_hash = hash_password(
        password,
        salt
    )

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO password_history
        (salt, password_hash)
        VALUES (?, ?)
    """, (salt.hex(), password_hash))

    connection.commit()
    connection.close()

    return True

# Initialize automatically
initialize_database()