from pydantic import BaseModel, Field


class CedulaEntrada(BaseModel):
    variancia: float = Field(ge=-20, le=20)
    assimetria: float = Field(ge=-30, le=30)
    curtose: float = Field(ge=-30, le=30)
    entropia: float = Field(ge=-20, le=20)


class PredicaoResposta(BaseModel):
    classe: int
    resultado: str
