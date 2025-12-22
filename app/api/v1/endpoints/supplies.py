from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import date 
from app.core.database import get_db
from app.schemas.supply import SupplyCreate, SupplyResponse
from app.services.supply_service import SupplyService

# rotas
router = APIRouter()

# Chama o Gerente
service = SupplyService()

# CRIAR 
@router.post("/abastecimentos", response_model=SupplyResponse)
async def criar_abastecimento(
    supply: SupplyCreate, 
    db: AsyncSession = Depends(get_db)
):
    return await service.create_supply(db, supply)

# MOSTRAR TUDO
@router.get("/abastecimentos", response_model=List[SupplyResponse])
async def listar_abastecimentos(
    page: int = 1, 
    size: int = 10,
    tipo_combustivel: Optional[str] = None,
    data: Optional[date] = None, 
    db: AsyncSession = Depends(get_db)
):
    return await service.list_supplies(db, page, size, tipo_combustivel, data)

#  HISTORICO DO MOTORISTA 
@router.get("/motoristas/{cpf}/historico", response_model=List[SupplyResponse])
async def historico_motorista(
    cpf: str, 
    db: AsyncSession = Depends(get_db)
):
    return await service.get_driver_history(db, cpf)