from sqlalchemy.orm import Session
from app.models.animal import Animal
from app.schemas.animal import AnimalCreate

def create_animal(db: Session, animal: AnimalCreate, tutor_id: int):
    db_animal = Animal(**animal.model_dump(), id_tutor=tutor_id)
    db.add(db_animal)
    db.commit()
    db.refresh(db_animal)
    return db_animal

def get_animais_by_tutor(db: Session, tutor_id: int, skip: int = 0, limit: int = 100):
    return db.query(Animal).filter(Animal.id_tutor == tutor_id).offset(skip).limit(limit).all()

def get_animal(db: Session, animal_id: int):
    return db.query(Animal).filter(Animal.id_animal == animal_id).first()