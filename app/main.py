from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import JSONResponse, PlainTextResponse
from uuid import uuid4
import httpx

from app.models import InputPayload, OutputPayload
from app.storage import store_result, get_result
from app.rate_limit import limiter
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

app = FastAPI(title="Realtime Shopping Assistant")

# Attach limiter to app state and add middleware
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

# Custom handler for rate limit errors
@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return PlainTextResponse("Rate limit exceeded", status_code=429)

API_KEY = "your-sellershorts-api-key"  # replace with env var

@app.post("/webhook")
@limiter.limit("10/minute")
async def webhook(request: Request, payload: InputPayload, x_sellershorts_key: str = Header(...)):
    # Authentication
    if x_sellershorts_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    request_id = str(uuid4())

    # Generate output (LLM logic inside OutputPayload.generate)
    output = await OutputPayload.generate(payload)

    # Store result for polling
    store_result(request_id, output.dict())

    # If callback URL provided, send result asynchronously
    if payload.callbackUrl:
        async with httpx.AsyncClient() as client:
            await client.post(payload.callbackUrl, json=output.dict())

    return JSONResponse({"requestId": request_id, "status": "processing"})


@app.get("/poll")
@limiter.limit("20/minute")
async def poll(request: Request, request_id: str):
    result = get_result(request_id)
    if not result:
        raise HTTPException(status_code=404, detail="Result not ready")
    return JSONResponse(result)