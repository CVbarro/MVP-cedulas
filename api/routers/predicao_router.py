from fastapi import APIRouter

from schemas.cedula_schema import CedulaEntrada, PredicaoResposta
from services.predicao_service import PredicaoService

router = APIRouter(prefix="/predicoes", tags=["Predições"])
service = PredicaoService()


@router.post("/", response_model=PredicaoResposta)
def prever_cedula(cedula: CedulaEntrada):
    return service.prever(cedula.model_dump())
