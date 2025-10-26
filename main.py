import os
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.api.api import api_router
import uvicorn

# --- DICIONÁRIO DE TRADUÇÃO (OPCIONAL, MAS RECOMENDADO) ---
PT_BR_VALIDATION_MSGS = {
    "string_too_short": "O campo deve ter no mínimo {min_length} caracteres.",
    "string_too_long": "O campo deve ter no máximo {max_length} caracteres.",
    "missing": "Este campo é obrigatório.",
    "invalid_email": "Formato de e-mail inválido.",
    "value_error": "Valor inválido.",
}


app = FastAPI(title="Vet Center API")

# --- 1. MANIPULADOR DE ERRO DE VALIDAÇÃO (422) ---
@app.exception_handler(RequestValidationError)
async def custom_validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Formata os erros de validação 422 do Pydantic para uma resposta amigável.
    """
    errors = {}
    for error in exc.errors():
        field = str(error['loc'][-1]) 
        error_type = error['type']
        
        template = PT_BR_VALIDATION_MSGS.get(error_type, error['msg'])
        
        if 'ctx' in error:
            try:
                message = template.format(**error['ctx'])
            except KeyError:
                message = template
        else:
            message = template
        
        errors[field] = message

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "titulo": "Erro de Validação",
            "detalhe": "Um ou mais campos falharam na validação.",
            "erros": errors
        }
    )

# --- 2. MANIPULADOR DE ERRO GENÉRICO (500) ---
@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    """
    Captura qualquer erro 500 inesperado e retorna uma resposta JSON genérica.
    """
    print(f"Erro 500 inesperado: {exc}")
    
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "titulo": "Erro Interno",
            "detalhe": "Ocorreu um erro interno inesperado. Algum campo, como CPF, já deve ter sido cadastrado."
        }
    )

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API do VetCenter!"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
