import asyncio
from app.core.database import engine, Base
from app.models import supply  # registra a tabela no Base

#inciar banco de dados  

async def create_tables():
    print("Conectando ao PostgreSQL...")
    async with engine.begin() as conn:


        await conn.run_sync(Base.metadata.create_all)
    print("Sucesso! Tabelas criadas no PostgreSQL.")

if __name__ == "__main__":
    asyncio.run(create_tables())