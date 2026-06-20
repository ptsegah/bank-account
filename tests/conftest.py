import pytest
import main
from bank_account import Bank_Account
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def fresh_account():
    return Bank_Account("TEST001", "Test User", "Checkings", 1000.0, True, 2020)


@pytest.fixture
def client(monkeypatch):
    fresh = Bank_Account("TEST001", "Test User", "Checkings", 1000.0, True, 2020)
    monkeypatch.setattr(main, "acc", fresh)
    return TestClient(app)
