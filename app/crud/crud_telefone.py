from sqlalchemy.orm import Session
from typing import List
from app.models.telefone import TelefoneTutor, TelefoneVeterinario
from app.schemas.telefone import TelefoneCreate

def create_telefones_for_tutor(db: Session, telefones: List[TelefoneCreate], tutor_id: int):
    for telefone in telefones:
        db_telefone = TelefoneTutor(**telefone.model_dump(), id_tutor=tutor_id)
        db.add(db_telefone)
    db.commit()

def create_telefones_for_veterinario(db: Session, telefones: List[TelefoneCreate], vet_id: int):
    for telefone in telefones:
        db_telefone = TelefoneVeterinario(**telefone.model_dump(), id_veterinario=vet_id)
        db.add(db_telefone)
    db.commit()