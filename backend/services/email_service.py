# services/email_service.py
from models.email_model import EmailBase, EmailCreate, EmailUpdate
from pymysql import OperationalError
from db_connection.db_connection import get_db_connection
import queries.email_queries as queries

def add_email_service(email: EmailCreate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                queries.insert_email(), 
                (
                    email.remetente,
                    email.assunto,
                    email.conteudo,
                )
            )
            conn.commit()
            list_emails = list_emails_service()
            return list_emails
    except OperationalError as e:
        print(f"Error occurred: {e}")
        raise RuntimeError("Falha ao adicionar email")
    finally:
        conn.close()

def list_emails_service():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(queries.select_all_emails())
            return cursor.fetchall()
    except OperationalError as e:
        print(f"Error occurred: {e}")
        raise RuntimeError("Falha ao listar emails")
    finally:
        conn.close()

def get_email_by_id_service(email_id: int):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(queries.select_email_by_id(), (email_id,))
            return cursor.fetchone()
    except OperationalError as e:
        print(f"Error occurred: {e}")
        raise RuntimeError(f"Falha ao buscar email de id {email_id}")
    finally:
        conn.close()

def update_email_service(email_id: int, email: EmailUpdate):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                queries.update_email_by_id(),
                (
                    email.remetente,
                    email.assunto,
                    email.conteudo,
                    email_id
                )
            )
            conn.commit()
            return get_email_by_id_service(email_id)
    except OperationalError as e:
        print(f"Error occurred: {e}")
        raise RuntimeError(f"Falha ao atualizar email de id {email_id}")
    finally:
        conn.close()

def delete_email_service(email_id: int):
    conn = get_db_connection()
    email_by_id = get_email_by_id_service(email_id)
    try:
        with conn.cursor() as cursor:
            cursor.execute(queries.delete_email_by_id(), (email_id,))
            conn.commit()
            return email_by_id
    except OperationalError as e:
        print(f"Error occurred: {e}")
        raise RuntimeError(f"Falha ao deletar email de id {email_id}")
    finally:
        conn.close()
