# db-testing-practice — pytest against a database

![tests](https://github.com/Taku-market/db-testing-practice/actions/workflows/tests.yml/badge.svg)

A small, focused demo of **testing database code with pytest** — using SQLite
(built into Python, no server required) and pytest fixtures for test isolation.

## What it shows

- **`db.py`** — simple data-access functions over a `users` table
  (`create_users_table`, `add_user`, `get_user_by_email`), using parameterized
  SQL queries (`?` placeholders — safe against SQL injection)
- **`test_db.py`** — pytest coverage that demonstrates the core DB-testing
  patterns:
  - a **fixture** that hands each test a **fresh in-memory database**, so tests
    are fully isolated from one another
  - a **round-trip** test (insert a user, read it back, confirm it matches)
  - the **not-found** path (querying a missing user returns `None`)
  - **constraint enforcement** — a duplicate email is rejected, tested with
    `pytest.raises(sqlite3.IntegrityError)` (testing that bad data *fails*
    correctly, not just that good data succeeds)

## Key idea: test isolation with an in-memory DB

```python
@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")  # throwaway DB in RAM
    db.create_users_table(connection)         # set up the schema
    yield connection                          # hand it to the test
    connection.close()                        # discard it afterwards
```

Every test gets its own clean database, built fresh and thrown away — so no
test can pollute another.

## Running the tests

```
pip install -r requirements.txt
python -m pytest -v
```
