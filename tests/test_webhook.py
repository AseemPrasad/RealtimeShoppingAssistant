from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_webhook_auth_fail():
    response = client.post("/webhook", headers={"X-SellerShorts-Key": "wrong"}, json={
        "productUrl": "https://shopify.com/products/test",
        "sessionId": "abc123"
    })
    assert response.status_code == 401

def test_webhook_success():
    response = client.post("/webhook", headers={"X-SellerShorts-Key": "your-sellershorts-api-key"}, json={
        "productUrl": "https://shopify.com/products/test",
        "sessionId": "abc123"
    })
    assert response.status_code == 200
    assert "requestId" in response.json()