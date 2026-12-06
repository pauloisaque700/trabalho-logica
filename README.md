# Sudoku SAT Solver

Trabalho de Lógica para resolução de Sudoku usando o SAT Solver Glucose4 (`pysat`).

Na tela, é possível digitar os números iniciais diretamente no tabuleiro, ou preencher com o exemplo pronto. Depois é só clicar em **Gerar Solução** para encontrar o resultado.

## Como rodar localmente

Clone o repositório:

```bash
git clone "https://github.com/pauloisaque700/trabalho-logica"
```

### Com Docker
Com o Docker aberto, execute na raiz do projeto:

```bash
docker compose up --build
```

Acesse no navegador: `http://localhost:5173`

---

### Sem Docker
Abra dois terminais na raiz do projeto:

**Terminal do Back-end:**
```bash
cd backend
uv sync
uv run uvicorn api.main:app --reload --app-dir src --port 8000
```

**Terminal do Front-end:**
```bash
cd frontend
npm install
npm run dev
```

Acesse no navegador: `http://localhost:5173`
