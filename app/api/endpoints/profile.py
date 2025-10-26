from fastapi import APIRouter, Depends
from typing import Union

from app.api import deps
from app.schemas import tutor as tutor_schema, veterinario as vet_schema

router = APIRouter()

@router.get("/me", response_model=Union[tutor_schema.TutorResponse, vet_schema.VeterinarioResponse])
def read_current_user_profile(
    current_user = Depends(deps.get_current_user),
):
    """
    Retorna as informações de perfil do usuário (tutor ou veterinário) atualmente logado.
    """
    return current_user