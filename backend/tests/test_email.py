from unittest.mock import patch, MagicMock
import pytest
from fastapi.testclient import TestClient
from app.app import app

client = TestClient(app)

# --- Teste de listagem de emails ---
@patch("services.email_service.get_db_connection")
def test_list_emails(mock_db):
    # Mock da conexão e cursor
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = [
        {"id": 1, "remetente": "teste@example.com", "assunto": "Assunto",
         "conteudo": "Conteudo", "dt_envio": "2025-08-29"}
    ]

    mock_conn = MagicMock()
    # Corrigindo para funcionar com "with conn.cursor() as cursor:"
    mock_conn.cursor.return_value.__enter__.return_value = mock_cursor
    mock_db.return_value = mock_conn

    response = client.get("/emails")
    print(response.json(), "response.json()")
    assert response.status_code == 200
    assert response.json() == [{
        "id": 1,
        "remetente": "teste@example.com",
        "assunto": "Assunto",
        "conteudo": "Conteudo",
        "dt_envio": "2025-08-29"
    }]


# --- Teste de criação de email ---
@patch("services.email_service.get_db_connection")
def test_add_email(mock_db):
    mock_cursor = MagicMock()
    mock_conn = MagicMock()
    mock_conn.cursor.return_value = mock_cursor
    mock_db.return_value = mock_conn

    payload = {
        "remetente": "novo@example.com",
        "assunto": "Assunto Teste",
        "conteudo": "Conteudo Teste"
    }
    response = client.post("/emails", json=payload)
    assert response.status_code == 201
    assert response.json() == {"message": "Email criado com sucesso"}

# --- Teste de deletar email ---
@patch("services.email_service.get_db_connection")
def test_delete_email(mock_db):
    mock_cursor = MagicMock()
    mock_conn = MagicMock()
    mock_conn.cursor.return_value = mock_cursor
    mock_db.return_value = mock_conn

    email_id = 1
    response = client.delete(f"/emails/{email_id}")
    assert response.status_code == 200
    assert response.json() == {"message": f"Email de id = {email_id} deletado com sucesso"}
