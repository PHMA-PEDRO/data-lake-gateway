from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Enum
import enum
from app.core.database import Base

#items
class TipoCombustivel(str, enum.Enum):
    GASOLINA = "GASOLINA"
    ETANOL = "ETANOL"
    DIESEL = "DIESEL"

# tabela
class Supply(Base):
    __tablename__ = "abastecimentos"
    #key unico
    id = Column(Integer, primary_key=True, index=True)

    # obrigatorios
    id_posto = Column(Integer, nullable=False)
    data_hora = Column(DateTime, nullable=False)
    tipo_combustivel = Column(Enum(TipoCombustivel), nullable=False)
    preco_por_litro = Column(Float, nullable=False)
    volume_abastecido = Column(Float, nullable=False)
    cpf_motorista = Column(String, index=True, nullable=False)
    # flag de anomalia
    improper_data = Column(Boolean, default=False)