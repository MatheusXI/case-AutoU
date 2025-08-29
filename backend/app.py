from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pymysql
import os
from dotenv import load_dotenv


load_dotenv()

app = FastAPI(title="API Emails")

# Modelo de dados
class Email(BaseModel):
    email: str

def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor
    )

# Rota para listar emails
@app.get("/emails")
def list_emails():
    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM emails")
        result = cursor.fetchall()
    conn.close()
    return result

# Rota para adicionar email
@app.post("/emails", status_code=201)
def add_email(email: Email):
    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("INSERT INTO emails (email) VALUES (%s)", (email.email,))
        conn.commit()
    conn.close()
    return {"message": "Email adicionado com sucesso!"}

# Rota para deletar email por id
@app.delete("/emails/{id}")
def delete_email(id: int):
    conn = get_db_connection()
    with conn.cursor() as cursor:
        cursor.execute("DELETE FROM emails WHERE id = %s", (id,))
        conn.commit()
    conn.close()
    return {"message": "Email deletado com sucesso!"}
