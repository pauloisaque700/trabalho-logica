import time
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from api.schemas import SudokuRequest, SudokuResponse
from services.sudoku_adapter import SudokuAdapter

app = FastAPI(title="Sudoku SAT")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/resolver", response_model=SudokuResponse)
def resolver(dados: SudokuRequest):
    for linha in dados.tabuleiro:
        if len(linha) != 9 or any(v < 0 or v > 9 for v in linha):
            raise HTTPException(
                status_code=400,
                detail="O tabuleiro deve ser uma matriz 9x9 com números de 0 a 9.",
            )

    inicio = time.perf_counter()
    solucao = SudokuAdapter.resolver(dados.tabuleiro)
    tempo_ms = round((time.perf_counter() - inicio) * 1000, 2)

    if solucao is None:
        return SudokuResponse(
            resolvido=False,
            solucao=None,
            tempo_ms=tempo_ms,
            mensagem="Não existe solução válida para este tabuleiro.",
        )

    return SudokuResponse(
        resolvido=True,
        solucao=solucao,
        tempo_ms=tempo_ms,
        mensagem=f"Resolvido em {tempo_ms} ms.",
    )
