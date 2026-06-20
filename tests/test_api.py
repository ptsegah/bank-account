def test_root(client):
    response = client.get("/")
    assert response.status_code == 200


def test_show_info(client):
    response = client.get("/bank-account/show-info")
    assert response.status_code == 200
    assert "Test User" in response.text


def test_deposit(client):
    response = client.get("/bank-account/deposit?amount=500")
    assert response.status_code == 200
    assert response.json()["balance"] == 1500.0


def test_withdraw(client):
    response = client.get("/bank-account/withdraw?amount=200")
    assert response.status_code == 200
    assert response.json()["balance"] == 800.0


def test_transfer(client):
    response = client.get("/bank-account/transfer?amount=100")
    assert response.status_code == 200
    assert response.json()["balance"] == 900.0


def test_withdraw_insufficient_leaves_balance_unchanged(client):
    # the endpoint returns 200 regardless, but the balance must not change
    response = client.get("/bank-account/withdraw?amount=99999")
    assert response.status_code == 200
    assert response.json()["balance"] == 1000.0


def test_deposit_missing_amount_param(client):
    response = client.get("/bank-account/deposit")
    assert response.status_code == 422


def test_deposit_non_numeric_amount(client):
    response = client.get("/bank-account/deposit?amount=abc")
    assert response.status_code == 422


def test_withdraw_negative_leaves_balance_unchanged(client):
    # negative amounts are rejected by Bank_Account.withdraw(); balance must not change
    response = client.get("/bank-account/withdraw?amount=-50")
    assert response.status_code == 200
    assert response.json()["balance"] == 1000.0
