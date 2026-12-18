def count_rows(database, table):
    database.execute("SELECT COUNT(*) AS total FROM " + table)
    return database.fetchone()["total"]


def test_new_request_is_saved_with_the_right_priority(client, login, database):
    login("customer")

    client.post("/new-request", data={
        "title": "Laptop will not start",
        "description": "The laptop in reception will not turn on at all.",
        "category": "Other",
        "can_work": "No",
    })

    database.execute("SELECT * FROM tickets WHERE ticket_ref = 'NET-00005'")
    ticket = database.fetchone()
    assert ticket["customer_id"] == 1
    assert ticket["priority"] == "High"


def test_short_description_is_refused(client, login, database):
    login("customer")

    response = client.post("/new-request", data={
        "title": "Laptop will not start",
        "description": "Broken",
        "category": "Other",
        "can_work": "No",
    })

    assert b"Please add a little more detail" in response.data
    assert count_rows(database, "tickets") == 4


def test_guide_shows_the_first_step(client, login):
    login("tier1")

    response = client.get("/knowledge-base/2/guide")

    assert b"Step 1 of 4" in response.data
    assert b"Check the printer is switched on" in response.data


def test_guide_step_that_does_not_exist(client, login):
    login("tier1")

    response = client.get("/knowledge-base/2/guide?step=5")

    assert response.status_code == 404


def test_booking_an_engineer(client, login, database):
    login("tier1")

    client.post("/scheduler", data={
        "ticket_id": "3",
        "engineer_id": "4",
        "date": "2027-01-11",
        "start": "09:00",
        "end": "10:00",
    })

    assert count_rows(database, "jobs") == 4
    database.execute("SELECT status FROM tickets WHERE ticket_id = 3")
    assert database.fetchone()["status"] == "Scheduled"


def test_clashing_booking_is_refused(client, login, database):
    login("tier1")

    response = client.post("/scheduler", data={
        "ticket_id": "3",
        "engineer_id": "4",
        "date": "2026-12-15",
        "start": "10:00",
        "end": "10:30",
    })

    assert b"This clashes with another job for this engineer" in response.data
    assert count_rows(database, "jobs") == 3


def test_access_denied_is_recorded(client, login, database):
    login("customer")

    client.get("/queue")

    database.execute("SELECT * FROM access_log")
    entry = database.fetchone()
    assert entry["user_id"] == 1
    assert entry["path"] == "/queue"


def test_manager_sees_the_security_log(client, login):
    login("customer")
    client.get("/queue")

    login("manager")
    response = client.get("/access-log")

    assert response.status_code == 200
    assert b"Jo Carter" in response.data

def test_booking_a_ticket_that_does_not_exist_is_refused(client, login, database):
    login("tier1")

    response = client.post("/scheduler", data={
        "ticket_id": "999",
        "engineer_id": "4",
        "date": "2027-01-11",
        "start": "09:00",
        "end": "10:00",
    })

    assert b"Choose a ticket and an engineer from the lists" in response.data
    assert count_rows(database, "jobs") == 3
