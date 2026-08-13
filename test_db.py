import sqlite3
import pytest

import db


@pytest.fixture
def conn():
    """Give each test a fresh, empty in-memory database with the table ready."""
    connection = sqlite3.connect(":memory:")
    db.create_users_table(connection)
    yield connection
    connection.close()


def test_add_then_get_user(conn):
    db.add_user(conn, "Alice", "alice@example.com")
    row = db.get_user_by_email(conn, "alice@example.com")
    assert row is not None
    assert row[1] == "Alice"          # name is the 2nd column (id, name, email)
    assert row[2] == "alice@example.com"

def test_get_missing_user(conn):
    row = db.get_user_by_email (conn, "nobody@example.com")
    assert row is None

def test_duplicate_email_rejected(conn):
    db.add_user(conn,"Alice", "alice@example.com")
    row = db.get_user_by_email(conn, "alice@example.com")
    with pytest.raises(sqlite3.IntegrityError):
        db.add_user(conn,"Tom", "alice@example.com")
    assert row is not None
    assert row[1] == "Alice"
    assert row[2] == "alice@example.com"
