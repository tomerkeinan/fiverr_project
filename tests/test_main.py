import sys
import os

# Add the parent directory to sys.path so we can import 'main'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_link():
    response = client.post("/links", json={
        "original_url": "https://www.google.com",
        "seller_id": "seller_test_1"
    })
    assert response.status_code == 200
    data = response.json()
    assert "short_code" in data
    assert data["original_url"] == "https://www.google.com"
    assert data["seller_id"] == "seller_test_1"
    # Removed return statement to fix Pytest warning

def test_create_duplicate_link_returns_same_code():
    response1 = client.post("/links", json={
        "original_url": "https://www.example.com",
        "seller_id": "seller_test_2"
    })
    code1 = response1.json()["short_code"]

    response2 = client.post("/links", json={
        "original_url": "https://www.example.com",
        "seller_id": "seller_test_2"
    })
    code2 = response2.json()["short_code"]

    assert code1 == code2

def test_redirect():
    # Create a link first
    response = client.post("/links", json={
        "original_url": "https://www.python.org",
        "seller_id": "seller_test_3"
    })
    short_code = response.json()["short_code"]

    # Test redirection
    # allow_redirects=False so we can check the 307 status instead of following it
    response = client.get(f"/{short_code}", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "https://www.python.org"

def test_stats():
    # Create a link
    response = client.post("/links", json={
        "original_url": "https://www.openai.com",
        "seller_id": "seller_test_4"
    })
    short_code = response.json()["short_code"]

    # Click it twice
    client.get(f"/{short_code}")
    client.get(f"/{short_code}")

    # Get stats
    response = client.get("/stats")
    assert response.status_code == 200
    stats = response.json()
    
    # Find our link in the stats
    link_stat = next((item for item in stats if item["short_code"] == short_code), None)
    assert link_stat is not None
    assert link_stat["total_clicks"] >= 2
    assert link_stat["total_earnings"] == link_stat["total_clicks"] * 0.05
