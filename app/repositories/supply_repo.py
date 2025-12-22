from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, cast, Date 
from datetime import date 
from app.models.supply import Supply
from app.schemas.supply import SupplyCreate

async def get_average_price(db: AsyncSession, tipo_combustivel: str):
    query = select(func.avg(Supply.preco_por_litro)).where(
        Supply.tipo_combustivel == tipo_combustivel
    )
    result = await db.execute(query)
    return result.scalar()

# arquivar
async def create(db: AsyncSession, supply: SupplyCreate, is_improper: bool):
    db_supply = Supply(
        **supply.model_dump(),
        improper_data=is_improper
    )
    
    db.add(db_supply)
    await db.commit()
    await db.refresh(db_supply)
    return db_supply

# relatorio com filtros
async def list_all(
    db: AsyncSession, 
    skip: int = 0, 
    limit: int = 10, 
    tipo_combustivel: str = None,
    data_filtro: date = None 
):
    query = select(Supply)
    
    # Filtro Combustível
    if tipo_combustivel:
        query = query.where(Supply.tipo_combustivel == tipo_combustivel)
    # Filtro Data 
    if data_filtro:
        query = query.where(cast(Supply.data_hora, Date) == data_filtro)
    
    # Paginação
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    return result.scalars().all()

# buscar motorista
async def get_by_driver(db: AsyncSession, cpf: str):
    query = select(Supply).where(Supply.cpf_motorista == cpf)
    result = await db.execute(query)
    return result.scalars().all()