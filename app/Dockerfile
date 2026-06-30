# Imagem base enxuta com Python
FROM python:3.12-slim

# Evita arquivos .pyc e garante saída de log sem buffer
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PASTA_DADOS=/dados

# Diretório de trabalho dentro do container
WORKDIR /app

# Instala as dependências primeiro (aproveita cache de camadas)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da aplicação
COPY coleta.py .

# Comando executado automaticamente ao iniciar o container
CMD ["python", "coleta.py"]
