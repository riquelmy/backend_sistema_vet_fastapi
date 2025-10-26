from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt 
from sqlalchemy.orm import Session
from pydantic import ValidationError
from typing import Union

from app.core.config import settings
from app.db.session import get_db
from app.models import tutor as tutor_model, veterinario as vet_model
from app.crud import crud_tutor, crud_veterinario

oauth2_scheme = HTTPBearer(auto_error=False)

UserType = Union[tutor_model.Tutor, vet_model.Veterinario]

def get_current_user(
    db: Session = Depends(get_db),
    token: HTTPAuthorizationCredentials | None = Depends(oauth2_scheme),
) -> UserType:
    
    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de autenticação não fornecido.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        payload = jwt.decode(
            token.credentials, 
            settings.SECRET_KEY, 
            algorithms=[settings.ALGORITHM]
        )
        email: str = payload.get("sub")
        role: str = payload.get("role")
        if email is None or role is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Não foi possível validar as credenciais (payload inválido).",
            )
    except (jwt.PyJWTError, ValidationError): 
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Não foi possível validar as credenciais (token inválido ou expirado).",
        )

    user = None
    if role == "tutor":
        user = crud_tutor.get_tutor_by_email(db, email=email)
    elif role == "veterinario":
        user = crud_veterinario.get_veterinario_by_email(db, email=email)
    
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    return user

def get_current_tutor(
    current_user: tutor_model.Tutor = Depends(get_current_user)
) -> tutor_model.Tutor:
    if not isinstance(current_user, tutor_model.Tutor):
        raise HTTPException(status_code=403, detail="Acesso não permitido para esta função.")
    return current_user

def get_current_veterinario(
    current_user: vet_model.Veterinario = Depends(get_current_user)
) -> vet_model.Veterinario:
    if not isinstance(current_user, vet_model.Veterinario):
        raise HTTPException(status_code=403, detail="Acesso não permitido para esta função.")
    return current_user