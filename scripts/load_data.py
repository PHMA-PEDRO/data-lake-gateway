import requests
import random
from faker import Faker
import time

# Configuração
API_URL = "http://localhost:8000/api/v1/abastecimentos"
TOTAL_REQUISICOES = 50 

fake = Faker('pt_BR') 

COMBUSTIVEIS = ["GASOLINA", "ETANOL", "DIESEL"]

def gerar_payload():
    # Escolhe o combustivel
    tipo = random.choice(COMBUSTIVEIS)
    
    # Define o preço (Simula variação de mercado)
    if tipo == "GASOLINA":
        preco_base = 5.50
    elif tipo == "ETANOL":
        preco_base = 3.80
    else:
        preco_base = 6.00
    
    # Adiciona uma variação pequena (+- 10%)
    preco_final = round(random.uniform(preco_base * 0.9, preco_base * 1.1), 2)
    
    # (Preço absurdo) para testar o sistema
    # 10% de chance de ser um erro
    if random.random() < 0.1:
        preco_final = preco_final * 2 
        print(f"Gerando anomalia intencional: {tipo} a R$ {preco_final}")

    return {
        "id_posto": random.randint(1, 100),
        "data_hora": fake.iso8601(), 
        "tipo_combustivel": tipo,
        "preco_por_litro": preco_final,
        "volume_abastecido": round(random.uniform(10.0, 80.0), 2),
        "cpf_motorista": fake.cpf() 
    }

def iniciar_ataque():
    print(f"Iniciando teste de carga: {TOTAL_REQUISICOES} envios...")
    
    sucessos = 0
    erros = 0
    
    for i in range(TOTAL_REQUISICOES):
        payload = gerar_payload()
        
        try:
            # Envia para api
            response = requests.post(API_URL, json=payload)
            
            if response.status_code == 200:
                dados = response.json()
                status = "ANOMALIA" if dados['improper_data'] else " OK"
                print(f"[{i+1}/{TOTAL_REQUISICOES}] Enviado: R$ {payload['preco_por_litro']} -> {status}")
                sucessos += 1
            else:
                print(f" Erro {response.status_code}: {response.text}")
                erros += 1
                
        except Exception as e:
            print(f"Erro de conexão: {e}")
            break
            
        # simula tráfego real
        time.sleep(0.1)

    print("-" * 30)
    print(f"Fim do teste. Sucessos: {sucessos} | Erros: {erros}")

if __name__ == "__main__":
    iniciar_ataque()