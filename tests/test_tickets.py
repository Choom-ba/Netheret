def read_ticket(database, ticket_id):
    database.execute("SELECT * FROM tickets WHERE ticket_id = %s", (ticket_id,))
    return database.fetchone()


def read_history(database, ticket_id):
    database.execute("SELECT message FROM ticket_updates WHERE ticket_id = %s", (ticket_id,))
    return [row["message"] for row in database.fetchall()]


def test_status_change_is_saved(client, login, database):
    login("tier1")

    client.post("/tickets/1", data={"status": "In progress"})

    assert read_ticket(database, 1)["status"] == "In progress"
    assert "Status changed from New to In progress" in read_history(database, 1)


def test_made_up_status_is_refused(client, login, database):
    login("tier1")

    response = client.post("/tickets/1", data={"status": "Banana"})

    assert b"Choose a status from the list" in response.data
    assert read_ticket(database, 1)["status"] == "New"


def test_resolved_ticket_gets_a_resolved_time(client, login, database):
    login("tier1")

    client.post("/tickets/1", data={"status": "Resolved"})

    assert read_ticket(database, 1)["resolved_at"] is not None


def test_assign_to_me(client, login, database):
    login("tier2")

    client.post("/tickets/1/assign")

    assert read_ticket(database, 1)["assigned_to"] == 3


def test_escalate_moves_the_ticket_up_a_tier(client, login, database):
    login("tier1")

    client.post("/tickets/1/escalate", data={"reason": "Remote fixes did not work"})

    ticket = read_ticket(database, 1)
    assert ticket["tier"] == 2
    assert ticket["assigned_to"] is None


def test_short_escalation_reason_is_refused(client, login, database):
    login("tier1")

    response = client.post("/tickets/1/escalate", data={"reason": "help"})

    assert b"Give a reason between 10 and 500 characters" in response.data
    assert read_ticket(database, 1)["tier"] == 1


def test_tier3_ticket_cannot_be_escalated(client, login):
    login("tier3")

    response = client.get("/tickets/4/escalate")

    assert response.status_code == 404


def test_customer_cannot_change_a_ticket(client, login, database):
    login("customer")

    response = client.post("/tickets/1", data={"status": "Closed"})

    assert response.status_code == 403
    assert read_ticket(database, 1)["status"] == "New"