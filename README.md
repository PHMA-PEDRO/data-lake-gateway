# ⛽ Data Lake Gateway API

API de ingestão de dados para o Sistema Nacional de Abastecimento. Desenvolvida como parte do desafio técnico para Engenheiro de Software.

## 🚀 Tecnologias

* **Linguagem:** Python 3.11+
* **Framework:** FastAPI
* **Banco de Dados:** PostgreSQL (Async SQLAlchemy)
* **Validação:** Pydantic (com validação de CPF real)
* **Infraestrutura:** Docker & Docker Compose
* **Qualidade:** Pytest (Testes Unitários) & Ruff (Linter)

## ⚙️ Funcionalidades

1.  **Ingestão de Dados (POST):** Recebe dados de abastecimento, valida CPF e detecta anomalias de preço (regra de 25% acima da média).
2.  **Consultas (GET):** Listagem paginada com filtros de data e combustível.
3.  **Histórico:** Consulta completa por motorista.
4.  **Health Check:** Rota de monitoramento.

## 🛠️ Como Rodar

### Via Docker (Recomendado)

Basta ter o Docker instalado e rodar:

```bash
docker-compose up --build
```
