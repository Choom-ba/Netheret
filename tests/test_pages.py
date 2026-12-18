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


def test_staff_can_log_a_request_for_a_customer(client, login, database):
    login("tier1")

    response = client.post("/new-request", data={
        "customer_id": "2",
        "title": "Scanner will not connect",
        "description": "They phoned to say the scanner has lost its connection.",
        "category": "Network",
        "can_work": "Slowly",
    })

    database.execute("SELECT * FROM tickets WHERE ticket_ref = 'NET-00005'")
    ticket = database.fetchone()
    assert ticket["customer_id"] == 2
    assert ticket["priority"] == "Medium"
    assert response.headers["Location"] == "/tickets/" + str(ticket["ticket_id"])

    # The history shows who logged it (user 2 is tier1)
    database.execute("SELECT * FROM ticket_updates WHERE ticket_id = %s", (ticket["ticket_id"],))
    assert database.fetchone()["user_id"] == 2


def test_staff_must_choose_a_real_customer(client, login, database):
    login("tier1")

    for customer_id in ["", "999", "abc"]:
        response = client.post("/new-request", data={
            "customer_id": customer_id,
            "title": "Scanner will not connect",
            "description": "They phoned to say the scanner has lost its connection.",
            "category": "Network",
            "can_work": "Slowly",
        })
        assert b"Choose the customer" in response.data

    assert count_rows(database, "tickets") == 4


def test_customer_cannot_log_a_request_for_another_company(client, login, database):
    login("customer")

    # A customer could add customer_id to the form by hand
    client.post("/new-request", data={
        "customer_id": "2",
        "title": "Laptop will not start",
        "description": "The laptop in reception will not turn on at all.",
        "category": "Other",
        "can_work": "No",
    })

    database.execute("SELECT customer_id FROM tickets WHERE ticket_ref = 'NET-00005'")
    assert database.fetchone()["customer_id"] == 1


def test_engineers_only_see_their_own_jobs(client, login, database):
    # All three sample jobs belong to the tier 3 engineer. Give job 2 to tier 2
    database.execute("UPDATE jobs SET engineer_id = 3 WHERE job_id = 2")

    login("tier2")
    page = client.get("/jobs").data
    assert b"Job 2" in page
    assert b"Job 1" not in page

    login("tier3")
    page = client.get("/jobs").data
    assert b"Job 1" in page
    assert b"Job 2" not in page


def test_engineer_cannot_use_another_engineers_job(client, login, database):
    login("tier2")

    assert client.get("/jobs/1").status_code == 403
    response = client.post("/jobs/1", data={"work": "Replaced the switch and tested it", "minutes": "45"})
    assert response.status_code == 403

    database.execute("SELECT completed FROM jobs WHERE job_id = 1")
    assert database.fetchone()["completed"] == 0


def test_manager_sees_every_job(client, login, database):
    database.execute("UPDATE jobs SET engineer_id = 3 WHERE job_id = 2")
    login("manager")

    page = client.get("/jobs").data

    assert b"Job 1" in page
    assert b"Job 2" in page
    assert b"Sam Okafor" in page
