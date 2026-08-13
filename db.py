import sqlite3


def create_users_table(conn):
    """Create the users table. id auto-increments; email must be unique."""
    conn.execute("""
        CREATE TABLE users (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            name  TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)
    conn.commit()


def add_user(conn, name, email):
    """Insert one user."""
    conn.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name, email),
    )
    conn.commit()


def get_user_by_email(conn, email):
    """Return the matching row as a tuple (id, name, email), or None if not found."""
    cursor = conn.execute(
        "SELECT id, name, email FROM users WHERE email = ?",
        (email,),
    )
    return cursor.fetchone()
