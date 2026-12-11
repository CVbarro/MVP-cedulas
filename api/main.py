from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.predicao_router import router

app = FastAPI(title="Detector de Cédulas API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)
app.include_router(router)
