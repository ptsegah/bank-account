from bank_account import Bank_Account


def test_deposit_increases_balance(fresh_account):
    fresh_account.deposit(200)
    assert fresh_account.get_balance() == 1200.0


def test_deposit_zero_rejected(fresh_account):
    result = fresh_account.deposit(0)
    assert "INVALID" in result.upper()
    assert fresh_account.get_balance() == 1000.0


def test_deposit_negative_rejected(fresh_account):
    result = fresh_account.deposit(-100)
    assert "INVALID" in result.upper()
    assert fresh_account.get_balance() == 1000.0


def test_withdraw_decreases_balance(fresh_account):
    result = fresh_account.withdraw(300)
    assert "withdrawn" in result
    assert fresh_account.get_balance() == 700.0


def test_withdraw_exact_balance(fresh_account):
    # withdrawing the full balance should succeed (balance goes to 0)
    fresh_account.withdraw(1000.0)
    assert fresh_account.get_balance() == 0.0


def test_withdraw_insufficient_balance(fresh_account):
    result = fresh_account.withdraw(9999)
    assert "Insufficient" in result
    assert fresh_account.get_balance() == 1000.0


def test_withdraw_inactive_account(fresh_account):
    fresh_account.makeAccountInactive()
    result = fresh_account.withdraw(100)
    assert "inactive" in result.lower()
    assert fresh_account.get_balance() == 1000.0


def test_withdraw_zero_rejected(fresh_account):
    result = fresh_account.withdraw(0)
    assert "invalid" in result.lower()
    assert fresh_account.get_balance() == 1000.0


def test_withdraw_negative_rejected(fresh_account):
    result = fresh_account.withdraw(-50)
    assert "invalid" in result.lower()
    assert fresh_account.get_balance() == 1000.0


def test_transfer_decreases_balance(fresh_account):
    result = fresh_account.transfer(400)
    assert result == "Transfer was Successful"
    assert fresh_account.get_balance() == 600.0


def test_transfer_exact_balance(fresh_account):
    # transferring the full balance should succeed
    result = fresh_account.transfer(1000.0)
    assert result == "Transfer was Successful"
    assert fresh_account.get_balance() == 0.0


def test_transfer_insufficient_funds(fresh_account):
    result = fresh_account.transfer(9999)
    assert result == "Insufficient Funds"
    assert fresh_account.get_balance() == 1000.0


def test_transfer_inactive_account(fresh_account):
    fresh_account.makeAccountInactive()
    result = fresh_account.transfer(100)
    assert "inactive" in result.lower()
    assert fresh_account.get_balance() == 1000.0


def test_transfer_negative_rejected(fresh_account):
    # BUG: transfer() evaluates `amount <= self.balance` before `amount <= 0`,
    # so a negative amount (e.g. -50 <= 1000) passes the first branch,
    # subtracts a negative number (increasing the balance), and returns success.
    # This test documents the correct expected behaviour; it currently fails.
    result = fresh_account.transfer(-50)
    assert "invalid" in result.lower()
    assert fresh_account.get_balance() == 1000.0


def test_make_account_inactive(fresh_account):
    fresh_account.makeAccountInactive()
    assert fresh_account.active == False


def test_get_balance(fresh_account):
    assert fresh_account.get_balance() == 1000.0


def test_show_account_info_contains_key_fields(fresh_account):
    info = fresh_account.show_account_info()
    assert "Test User" in info
    assert "TEST001" in info
    assert "1000" in info


def test_show_account_year(fresh_account):
    # account_year=2020, current_year is hardcoded to 2026 in the class
    result = fresh_account.show_account_year()
    assert "6" in result
