from sqlalchemy.orm import Session
from app.models.faq import Faq

def get_faqs(db: Session, skip: int = 0, limit: int = 100) -> list[Faq]:
    """
    Busca todas as FAQs do banco de dados com paginação.
    """
    return db.query(Faq).offset(skip).limit(limit).all()