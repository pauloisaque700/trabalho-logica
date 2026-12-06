import { useState } from 'react';
import './App.css';

const TABULEIRO_VAZIO = () =>
  Array.from({ length: 9 }, () => Array(9).fill(0));

const TABULEIRO_EXEMPLO = [
  "5 3 0 0 7 0 0 0 0",
  "6 0 0 1 9 5 0 0 0",
  "0 9 8 0 0 0 0 6 0",
  "8 0 0 0 6 0 0 0 3",
  "4 0 0 8 0 3 0 0 1",
  "7 0 0 0 2 0 0 0 6",
  "0 6 0 0 0 0 2 8 0",
  "0 0 0 4 1 9 0 0 5",
  "0 0 0 0 8 0 0 7 9",
].map((linha) => linha.split(" ").map(Number));

export default function App() {
  const [tabuleiro, setTabuleiro] = useState(TABULEIRO_VAZIO);
  const [iniciais, setIniciais] = useState(TABULEIRO_VAZIO);
  const [resolvido, setResolvido] = useState(false);
  const [status, setStatus] = useState({
    texto: 'Digite os números iniciais no tabuleiro ou clique em "Preencher Exemplo".',
    tipo: '',
  });
  const [carregando, setCarregando] = useState(false);

  const handleChange = (linha, coluna, valorDigitado) => {
    if (resolvido) return;

    const ultimoCaractere = valorDigitado.slice(-1);
    const numero = /^[1-9]$/.test(ultimoCaractere) ? Number(ultimoCaractere) : 0;

    const novoTabuleiro = tabuleiro.map((r, i) =>
      r.map((c, j) => (i === linha && j === coluna ? numero : c))
    );

    setTabuleiro(novoTabuleiro);
    setIniciais(novoTabuleiro);
    setStatus({
      texto: 'Pronto para resolver. Clique em "Gerar Solução".',
      tipo: '',
    });
  };

  const preencherExemplo = () => {
    const copia = TABULEIRO_EXEMPLO.map((linha) => [...linha]);
    setTabuleiro(copia);
    setIniciais(copia);
    setResolvido(false);
    setStatus({
      texto: 'Tabuleiro de exemplo carregado. Clique em "Gerar Solução".',
      tipo: '',
    });
  };

  const reiniciar = () => {
    setTabuleiro(TABULEIRO_VAZIO());
    setIniciais(TABULEIRO_VAZIO());
    setResolvido(false);
    setStatus({
      texto: 'Tabuleiro reiniciado. Digite novos números.',
      tipo: '',
    });
  };

  const gerarSolucao = async () => {
    setCarregando(true);
    setStatus({ texto: 'Gerando cláusulas CNF e executando Glucose4...', tipo: '' });

    try {
      const baseUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const resposta = await fetch(`${baseUrl}/api/resolver`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ tabuleiro }),
      });

      const dados = await resposta.json();

      if (!resposta.ok) {
        throw new Error(dados.detail || 'Erro na requisição.');
      }

      if (dados.resolvido) {
        setTabuleiro(dados.solucao);
        setResolvido(true);
        setStatus({ texto: dados.mensagem, tipo: 'sucesso' });
      } else {
        setStatus({ texto: dados.mensagem, tipo: 'erro' });
      }
    } catch (erro) {
      setStatus({
        texto: `Erro ao conectar com a API: ${erro.message}`,
        tipo: 'erro',
      });
    } finally {
      setCarregando(false);
    }
  };

  return (
    <div className="app-wrapper">
      <div className="board-section">
        <div className="grid">
          {tabuleiro.map((linha, i) =>
            linha.map((valor, j) => {
              const ehCalculado = valor !== 0 && iniciais[i][j] === 0;
              const bordaInferior = i === 2 || i === 5 ? 'row-border-bottom' : '';

              return (
                <input
                  key={`${i}-${j}`}
                  type="text"
                  inputMode="numeric"
                  className={`cell ${bordaInferior} ${ehCalculado ? 'solved' : ''}`}
                  value={valor === 0 ? '' : valor}
                  onChange={(e) => handleChange(i, j, e.target.value)}
                  disabled={carregando || resolvido}
                />
              );
            })
          )}
        </div>
      </div>

      <div className="control-panel">
        <div className="header">
          <h1>Sudoku SAT Solver</h1>
          <p className="subtitle">Resolução via Lógica Proposicional (Glucose4)</p>
        </div>

        <div className="legend">
          <div className="legend-item">
            <span className="dot user"></span>
            <span>Entrada inicial</span>
          </div>
          <div className="legend-item">
            <span className="dot sat"></span>
            <span>Solução SAT</span>
          </div>
        </div>

        <div className="actions">
          <button
            className="btn-primary"
            onClick={gerarSolucao}
            disabled={carregando || resolvido}
          >
            {carregando ? 'Processando...' : 'Gerar Solução'}
          </button>
          <button
            className="btn-secondary"
            onClick={preencherExemplo}
            disabled={carregando}
          >
            Preencher Com Exemplo Do Arquivo Do Professor
          </button>
          <button
            className="btn-danger"
            onClick={reiniciar}
            disabled={carregando}
          >
            Reiniciar Tabuleiro
          </button>
        </div>

        <div className={`status-box ${status.tipo}`}>{status.texto}</div>
      </div>
    </div>
  );
}
