from pathlib import Path

import pymysql
import pytest
from werkzeug.security import generate_password_hash

import app as servicehub

TEST_DATABASE = "servicehub_test"
TEST_PASSWORD = "made-up-for-tests"
DATABASE_FOLDER = Path(__file__).parent.parent / "database"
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


@pytest.fixture
def client(database, monkeypatch):
    def connect_to_test_database(**settings):
        settings["database"] = TEST_DATABASE
        return real_connect(**settings)

    monkeypatch.setattr(servicehub.pymysql, "connect", connect_to_test_database)
    monkeypatch.setitem(servicehub.app.config, "TESTING", True)
    monkeypatch.setitem(servicehub.app.config, "WTF_CSRF_ENABLED", False)
    return servicehub.app.test_client()


@pytest.fixture
def login(client):
    def send(role, password=TEST_PASSWORD):
        return client.post("/login", data={"email": role + "@netheret.com", "password": password})
    return send