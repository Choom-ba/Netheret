def test_right_password_opens_the_queue(login):
    response = login("tier1")

    assert response.status_code == 302
    assert response.headers["Location"] == "/queue"


def test_wrong_password_is_refused(login):
    response = login("tier1", password="this-is-not-it")

    assert b"Incorrect email or password" in response.data


def test_account_locks_after_five_wrong_passwords(login):
    for attempt in range(5):
        login("tier1", password="this-is-not-it")

    response = login("tier1")

    assert b"Too many wrong passwords" in response.data


def test_customer_cannot_open_the_queue(client, login):
    login("customer")

    response = client.get("/queue")

    assert response.status_code == 403