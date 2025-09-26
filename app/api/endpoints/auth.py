from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.crud import crud_tutor, crud_veterinario
from app.core.security import create_access_token, verify_password
from app.db.session import get_db
from app.schemas.token import Token, LoginRequest

router = APIRouter()

@router.post("/login", response_model=Token)
def login_for_access_token(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = None
    role = None

    tutor = crud_tutor.get_tutor_by_email(db, email=login_data.username)
    if tutor and verify_password(login_data.password, tutor.senha_hash):
        user = tutor
        role = "tutor"

    if not user:
        veterinario = crud_veterinario.get_veterinario_by_email(db, email=login_data.username)
        if veterinario and verify_password(login_data.password, veterinario.senha_hash):
            user = veterinario
            role = "veterinario"

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": user.email, "role": role})
    return {"access_token": access_token, "token_type": "bearer"}