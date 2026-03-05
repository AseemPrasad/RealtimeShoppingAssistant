import requests

url = "http://127.0.0.1:8000/webhook"
headers = {
    "Content-Type": "application/json",
    "X-SellerShorts-Key": "your-sellershorts-api-key"
}
data = {
    "productUrl": "https://shopify.com/products/eco-friendly-shoes",
    "sessionId": "user_456_session_2026",
    "cartContents": '[{"sku":"123","qty":1}]',
    "trafficSource": "google_ads"
}

resp = requests.post(url, headers=headers, json=data)
print(resp.json())