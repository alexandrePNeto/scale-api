from fastapi import FastAPI

from fastapi import Request
from fastapi import Response

from routes import user

app = FastAPI()

@app.middleware("http")
async def custom_middleware(request: Request, call_next) -> Response:
    print(f"Middleware customizado executado antes da requisição em: {request.url}")
    response: Response = await call_next(request)
    print(f"Middleware customizado executado depois da requisição. Status: {response.status_code}")
    return response

app.include_router(user.router)
