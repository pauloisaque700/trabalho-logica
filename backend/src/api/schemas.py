from pydantic import BaseModel, Field


class SudokuRequest(BaseModel):
    tabuleiro: list[list[int]] = Field(min_length=9, max_length=9)


class SudokuResponse(BaseModel):
    resolvido: bool
    solucao: list[list[int]] | None = None
    tempo_ms: float
    mensagem: str
