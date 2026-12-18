# Set-up for the automated tests. pytest reads this file by itself.
# Every test gets a new test database, so the real one is never used

from pathlib import Path

import pymysql
import pytest
from werkzeug.security import generate_password_hash

import app as servicehub

TEST_DATABASE = "servicehub_test"
TEST_PASSWORD = "made-up-for-tests"
DATABASE_FOLDER = Path(__file__).parent.parent / "database"
# Keep the real connect function, because client() below replaces it
real_connect = pymysql.connect


def connect(database=None):
    return real_connect(
        host="localhost",
        user="root",
        password="",
        database=database,
        cursorclass=pymysql.cursors.DictCursor,
        client_flag=pymysql.constants.CLIENT.MULTI_STATEMENTS,
        autocommit=True,
    )


# Build the test database, let the test run, then delete the database
@pytest.fixture
def database():
    db = connect()
    with db.cursor() as cursor:
        cursor.execute("DROP DATABASE IF EXISTS " + TEST_DATABASE)
        for name in ["schema.sql", "seed.sql"]:
            sql = (DATABASE_FOLDER / name).read_text(encoding="utf-8")
            cursor.execute(sql.replace("servicehub", TEST_DATABASE))
            while cursor.nextset():
                pass
        cursor.execute("UPDATE users SET password_hash = %s", (generate_password_hash(TEST_PASSWORD),))
        yield cursor
        cursor.execute("DROP DATABASE IF EXISTS " + TEST_DATABASE)
    db.close()


# A pretend browser. The app's own get_db() runs, but only on the test database
@pytest.fixture
def client(database, monkeypatch):
    def connect_to_test_database(**settings):
        settings["database"] = TEST_DATABASE
        return real_connect(**settings)

    monkeypatch.setattr(servicehub.pymysql, "connect", connect_to_test_database)
    monkeypatch.setitem(servicehub.app.config, "TESTING", True)
    # The tests send forms without opening the page first, so they have no token
    monkeypatch.setitem(servicehub.app.config, "WTF_CSRF_ENABLED", False)
    return servicehub.app.test_client()


# Log in as any role, for example login("tier1")
@pytest.fixture
def login(client):
    def send(role, password=TEST_PASSWORD):
        return client.post("/login", data={"email": role + "@netheret.com", "password": password})
    return send