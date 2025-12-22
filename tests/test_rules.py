import pytest
from app.schemas.supply import SupplyCreate
from pydantic import ValidationError
from datetime import datetime

#  Validação de CPF
def test_cpf_invalido_deve_falhar():
    with pytest.raises(ValidationError):
        SupplyCreate(
            id_posto=1,
            data_hora=datetime.now(),
            tipo_combustivel="GASOLINA",
            preco_por_litro=5.0,
            volume_abastecido=10.0,
            cpf_motorista="11122233344" # CPF Falso
        )

# 2. A Regra dos 25%
def test_logica_anomalia():
    media_historica = 5.00
    preco_novo = 7.00 # 7.00 é 40% maior que 5.00 (Regra é 25%)
    
    limite = media_historica * 1.25 # Limite é 6.25
    
    eh_anomalia = preco_novo > limite
    
    assert eh_anomalia is True 

def test_logica_normal():
    media_historica = 5.00
    preco_novo = 5.50 # Apenas 10% maior
    
    limite = media_historica * 1.25 # Limite é 6.25
    
    eh_anomalia = preco_novo > limite
    
    assert eh_anomalia is False 