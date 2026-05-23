from fastapi import FastAPI, Request, Response
from contextlib import asynccontextmanager
from fastapi import HTTPException
import httpx

app = FastAPI()

SERVICE_MAP = {
    "catalog": {
        "base_url": "http://localhost:8003",
        "path": "catalog"
    },
    "order": {
        "base_url": "http://localhost:8002",
        "path": "order"
    },
    "user": {
        "base_url": "http://localhost:8001",
        "path": "user"
    }
}


@app.get("/{service}")
async def proxy_list(service: str):
    service_conf = SERVICE_MAP.get(service)
    print(service_conf, "Asdasdasdasd")
    if not service_conf:
        raise HTTPException(status_code=404, detail="Service not found")

    async with httpx.AsyncClient() as client:
        res = await client.get(
            f"{service_conf['base_url']}/{service_conf['path']}"
        )
        return res.json()






# import httpx

# SERVICES = {
#     "catalog": "http://localhost:8001",
#     "order":   "http://localhost:8002",
#     "user":    "http://localhost:8003",
# }

# client: httpx.AsyncClient


# @asynccontextmanager
# async def lifespan(_app: FastAPI):
#     global client
#     client = httpx.AsyncClient(timeout=30.0)
#     yield
#     await client.aclose()


# app = FastAPI(lifespan=lifespan)


# @app.api_route("/{service}/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
# async def proxy(service: str, path: str, request: Request):
#     base_url = SERVICES.get(service)
#     if base_url is None:
#         return Response(content=f"Unknown service: '{service}'", status_code=404)

#     target_url = f"{base_url}/{service}/{path}"

#     response = await client.request(
#         method=request.method,
#         url=target_url,
#         headers={k: v for k, v in request.headers.items() if k.lower() != "host"},
#         content=await request.body(),
#         params=request.query_params,
#     )

#     return Response(
#         content=response.content,
#         status_code=response.status_code,
#         headers=dict(response.headers),
#     )