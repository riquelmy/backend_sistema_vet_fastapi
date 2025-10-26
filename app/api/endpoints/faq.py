from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.schemas.faq import FaqResponse 
from app.crud import crud_faq

router = APIRouter()

@router.get("/", response_model=List[FaqResponse])
def get_all_faqs(db: Session = Depends(get_db)):
    """
    Retorna todas as perguntas e respostas do FAQ.
    """
    return crud_faq.get_faqs(db)