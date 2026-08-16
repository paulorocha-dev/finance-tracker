# Imagem base leve com Python 3.12
FROM python:3.12-slim

# Evita que o Python gere arquivos .pyc e força output sem buffer
# (assim os logs aparecem em tempo real no `docker logs`)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Copiamos apenas o requirements.txt primeiro. Isso é uma otimização de
# cache do Docker: se o código mudar mas as dependências não, o Docker
# reaproveita essa camada e não reinstala tudo do zero a cada build.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Agora copiamos o resto do código
COPY . .

EXPOSE 8000

# --reload é ótimo para desenvolvimento (recarrega o servidor a cada mudança
# de código). Em produção, isso é removido (veremos no Dockerfile de prod
# ou via variável de ambiente mais adiante).
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
