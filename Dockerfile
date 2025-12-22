# versão Python
FROM python:3.11-slim

# Evita que o Python segure logs na memória 
ENV PYTHONUNBUFFERED=1

# Cria a pasta /app dentro do container
WORKDIR /app

# Instala as dependências do sistema necessárias para o driver do Postgres
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copia os requisitos e instala
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o resto do código
COPY . .

# Comando padrão ao ligar 
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]