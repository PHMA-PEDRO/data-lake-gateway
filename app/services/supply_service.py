from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date # <--- Importação necessária para o tipo de dado
from app.repositories import supply_repo
from app.schemas.supply import SupplyCreate

class SupplyService:
    # 1. Regra de Negócio de Criação (Mantivemos igual)
    async def create_supply(self, db: AsyncSession, supply_in: SupplyCreate):
        avg_price = await supply_repo.get_average_price(db, supply_in.tipo_combustivel)
        
        is_improper = False
        if avg_price is not None:
            # Regra: Se preço > Média + 25%
            if supply_in.preco_por_litro > (avg_price * 1.25):
                is_improper = True
        
        return await supply_repo.create(db, supply_in, is_improper)

    # 2. Regra de Listagem (ATUALIZADA)
    async def list_supplies(
        self, 
        db: AsyncSession, 
        page: int, 
        size: int, 
        tipo: str = None, 
        data: date = None # <--- Recebe a data aqui
    ):
        skip = (page - 1) * size
        # E repassa para o repositório aqui (data_filtro=data)
        return await supply_repo.list_all(
            db, 
            skip=skip, 
            limit=size, 
            tipo_combustivel=tipo, 
            data_filtro=data
        )

    # 3. Histórico do Motorista (Mantivemos igual)
    async def get_driver_history(self, db: AsyncSession, cpf: str):
        return await supply_repo.get_by_driver(db, cpf)