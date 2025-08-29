from fastapi import APIRouter, HTTPException
from typing import List
from models.email_model import EmailResponse, EmailCreate, EmailBase
from services.email_service import add_email_service, get_email_by_id_service, list_emails_service, update_email_service, delete_email_service

router = APIRouter(
    prefix="/emails",
    tags=["emails"]
)

# Listar todos os emails
@router.get("/", response_model=List[EmailBase])
def list_emails():
    try:
        list_emails = list_emails_service()
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    return list_emails

# Adicionar email
@router.post("/", response_model=List[EmailBase], status_code=201)
def add_email(email: EmailCreate):
    try:
        return add_email_service(email)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Buscar email por id
@router.get("/{id}", response_model=EmailBase)
def get_email(id: int):
    try:
        result = get_email_by_id_service(id)
        if not result:
            raise HTTPException(status_code=404, detail="Email não encontrado")
        return result
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Atualizar email
@router.put("/{id}", response_model=EmailBase)
def update_email(id: int, email: EmailCreate):
    try:
        result = update_email_service(id, email)
        if not result:
            raise HTTPException(status_code=404, detail="Email não encontrado")
        return result
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Deletar email
@router.delete("/{id}", response_model=EmailBase)
def delete_email(id: int):
    try:
        result = delete_email_service(id)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    if not result:
        raise HTTPException(status_code=404, detail="Email não encontrado")
    return {"message": "Email deletado com sucesso"}
