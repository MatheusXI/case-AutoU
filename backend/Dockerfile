# Imagem base com Python
FROM python:3.11

# Definir diretório de trabalho dentro do container
WORKDIR /app

# Copiar arquivos do projeto para dentro do container
COPY . /app

# Instalar dependências
RUN pip install --no-cache-dir fastapi uvicorn pymysql python-dotenv cryptography


# Comando para rodar o uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
