# Real-Time Shopping Assistant

A FastAPI-based agent for SellerShorts, deployed on Railway.

## Features
- Webhook endpoint with authentication
- Callback delivery
- Polling support
- Rate limiting
- LLM integration via OpenRouter

## Run Locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload