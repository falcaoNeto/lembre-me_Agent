from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.controllers.routes import router
import uvicorn

app = FastAPI()

# CORS (libera o front local)
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    # adicione outros domínios aqui quando publicar (ex.: "https://seu-dominio.com")
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=False,   # deixe True só se for usar cookies/sessão
    allow_methods=["*"],       # inclui OPTIONS para preflight
    allow_headers=["*"],
)

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8003, reload=True)
