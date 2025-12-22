from pydantic import BaseModel, field_validator, ConfigDict
from datetime import datetime
from enum import Enum
from validate_docbr import CPF 

# opções de combustível
class TipoCombustivelSchema(str, Enum):
    GASOLINA = "GASOLINA"
    ETANOL = "ETANOL"
    DIESEL = "DIESEL"

# entrada de dados
class SupplyCreate(BaseModel):
    id_posto: int
    data_hora: datetime
    tipo_combustivel: TipoCombustivelSchema
    preco_por_litro: float
    volume_abastecido: float
    cpf_motorista: str

    # regras

    # Regra Validar CPF 

    @field_validator('cpf_motorista')
    def validar_cpf_real(cls, v):
        validador = CPF()
        # Se o CPF for falso  para tudo 
        if not validador.validate(v):
            raise ValueError('CPF inválido! Verifique os números.')
        return v

    # Regra Validar Preço sem negativo nem zero
    @field_validator('preco_por_litro')
    def validar_preco(cls, v):
        if v <= 0:
            raise ValueError('O preço deve ser maior que zero.')
        return v

# saida
class SupplyResponse(SupplyCreate):
    id: int
    improper_data: bool

    model_config = ConfigDict(from_attributes=True)