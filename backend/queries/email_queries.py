# queries/email_queries.py

def insert_email():
    return """
    INSERT INTO emails 
    (remetente, assunto, conteudo, dt_envio) 
    VALUES (%s, %s, %s, NOW())
    """

def select_all_emails():
    return "SELECT * FROM emails;"

def select_email_by_id():
    return "SELECT * FROM emails WHERE id = %s"

def update_email_by_id():
    return """
    UPDATE emails 
    SET remetente=%s, assunto=%s, conteudo=%s, categoria=%s, resposta_automatica=%s 
    WHERE id=%s
    """

def delete_email_by_id():
    return "DELETE FROM emails WHERE id = %s"
