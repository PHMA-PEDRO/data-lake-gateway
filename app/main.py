from fastapi import FastAPI
from app.api.v1.endpoints import supplies

# iniciando app

app = FastAPI(title="Gateway de Abastecimento - Data Lake")


app.include_router(supplies.router, prefix="/api/v1")

# Rota de teste 
@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "version": "1.0.0",
        "service": "Fuel Gateway"
    }