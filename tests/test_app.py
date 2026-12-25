import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app, calculate_sip_future_value, get_fund_category


def test_sip_zero_return():
    assert calculate_sip_future_value(1000, 0, 1) == 12000


def test_sip_positive_return():
    assert calculate_sip_future_value(1000, 12, 1) > 12000


def test_recommendation_rules():
    assert get_fund_category("Low", "Wealth Creation", 10) == "Debt Mutual Fund"
    assert get_fund_category("Moderate", "Retirement", 20) == "Hybrid Mutual Fund"
    assert get_fund_category("High", "Wealth Creation", 15) == "Equity Mutual Fund"


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"FinWise" in response.data


def test_planner_page(client):
    response = client.get("/planner")
    assert response.status_code == 200
    assert b"investment" in response.data.lower()


def test_recommendation_page(client):
    response = client.post("/recommend", data={
        "age": "25",
        "income": "50000",
        "investment": "5000",
        "risk": "Moderate",
        "goal": "Retirement",
        "years": "10",
        "return_rate": "10",
    })
    assert response.status_code == 200
    assert b"Hybrid Mutual Fund" in response.data


def test_rejects_invalid_investment(client):
    response = client.post("/recommend", data={
        "age": "25",
        "income": "50000",
        "investment": "60000",
        "risk": "High",
        "goal": "Wealth Creation",
        "years": "10",
        "return_rate": "10",
    })
    assert response.status_code == 400
