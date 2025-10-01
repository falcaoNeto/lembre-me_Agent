# 1. Imagem base do Python
FROM python:3.12-slim

# 2. Define diretório de trabalho dentro do container
WORKDIR /app

# 3. Copia arquivo de dependências
COPY requirements.txt .

# 4. Instala dependências (sem cache pra imagem ficar menor)
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copia o restante do projeto
COPY . .

# 6. Expõe a porta que o FastAPI vai rodar
EXPOSE 8000

# 7. Comando para rodar a aplicação com uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
