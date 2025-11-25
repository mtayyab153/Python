# from fastapi import FastAPI, Request

# app = FastAPI()

# @app.get("/get-ip")
# async def get_ip(request: Request):
#     client_host = request.client.host
#     return {"client_ip": client_host}


# from fastapi import FastAPI, Request

# app = FastAPI()

#  Middleware definition
# @app.middleware("http")
# async def simple_middleware(request: Request, call_next):
#     # Before request is processed
#     print("➡️ Request is coming...")

#     response = await call_next(request)  # Pass request to the actual API endpoint

#     # After response is processed
#     print("⬅️ Response is going...")

#     return response


#  A simple route
# @app.get("/")
# async def home():
#     return {"message": "Hello from FastAPI!"}



from fastapi import FastAPI
# from redis import Redis
import redis.asyncio as redis
import httpx
import json

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    # Async Redis client
    app.state.redis = redis.Redis(host='localhost', port=6379, decode_responses=True)
    app.state.http_client = httpx.AsyncClient()

@app.on_event("shutdown")
async def shutdown_event():
    # Properly close connections
    app.state.redis.close()

@app.get("/entries")
async def get_entries():
    redis_client = app.state.redis
    http_client = app.state.http_client

    # Try cache first
    cached_value = await redis_client.get("entries")
    if cached_value:
        return json.loads(cached_value)  # string → dict

    # Fetch fresh data
    response = await http_client.get("https://openlibrary.org/subjects/love.json?limit=101")
    response.raise_for_status()
    data = response.json()  # already dict

    # Save to cache (must serialize)
    await redis_client.set("entries", json.dumps(data), ex=3600)

    return data