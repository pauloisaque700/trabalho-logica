#O poder da amizade!

from pysat.solvers import Glucose4

class SudokuSolver:

    def __init__(self, casas_preenchidas):
        self.solver = Glucose4()
        self.casas_preenchidas = casas_preenchidas

    #converte linha, coluna e valor em uma variável SAT
    def var(self, linha, coluna, valor):
        return 81 * (linha - 1) + 9 * (coluna - 1) + valor

    #adiciona as restrições do Sudoku
    def criar_restricoes(self):

        #cada célula deve possuir pelo menos um valor
        for linha in range(1, 10):
            for coluna in range(1, 10):

                clausula = [
                    self.var(linha, coluna, valor)
                    for valor in range(1, 10)
                ]

                self.solver.add_clause(clausula)

        #cada célula deve possuir no máximo um valor
        for linha in range(1, 10):
            for coluna in range(1, 10):

                for v1 in range(1, 10):
                    for v2 in range(v1 + 1, 10):

                        self.solver.add_clause([
                            -self.var(linha, coluna, v1),
                            -self.var(linha, coluna, v2)
                        ])

        #não pode haver valores repetidos em uma linha
        for linha in range(1, 10):
            for valor in range(1, 10):

                for c1 in range(1, 10):
                    for c2 in range(c1 + 1, 10):

                        self.solver.add_clause([
                            -self.var(linha, c1, valor),
                            -self.var(linha, c2, valor)
                        ])

        #não pode haver valores repetidos em uma coluna
        for coluna in range(1, 10):
            for valor in range(1, 10):

                for l1 in range(1, 10):
                    for l2 in range(l1 + 1, 10):

                        self.solver.add_clause([
                            -self.var(l1, coluna, valor),
                            -self.var(l2, coluna, valor)
                        ])

        #não pode haver valores repetidos em um quadrante 3x3
        for qy in range(1, 4):
            for qx in range(1, 4):
                for valor in range(1, 10):

                    celulas = []

                    for dy in range(3):
                        for dx in range(3):

                            linha = dy + (3 * (qy - 1)) + 1
                            coluna = dx + (3 * (qx - 1)) + 1

                            celulas.append((linha, coluna))

                    for i in range(len(celulas)):
                        for j in range(i + 1, len(celulas)):

                            l1, c1 = celulas[i]
                            l2, c2 = celulas[j]

                            self.solver.add_clause([
                                -self.var(l1, c1, valor),
                                -self.var(l2, c2, valor)
                            ])

    #adiciona os números que já estão preenchidos
    def adicionar_valores(self):

        for casa in self.casas_preenchidas:

            a, b, c, d, e = map(int, casa.split("_"))

            #converte a posição local do quadrante
            #para a posição global do tabuleiro

            linha = b + (3 * (d - 1))
            coluna = c + (3 * (e - 1))

            self.solver.add_clause([
                self.var(linha, coluna, a)
            ])

    #Resolve o Sudoku
    def resolver(self):

        self.criar_restricoes()
        self.adicionar_valores()

        if not self.solver.solve():
            print("Não existe solução para este Sudoku.")
            return None

        modelo = self.solver.get_model()

        tabuleiro = [[0 for _ in range(9)] for _ in range(9)]

        #Extrai os valores verdadeiros do modelo SAT
        for literal in modelo:

            if literal > 0:

                #Recupera linha, coluna e valor
                n = literal - 1

                linha = n // 81 + 1
                coluna = (n % 81) // 9 + 1
                valor = n % 9 + 1

                tabuleiro[linha - 1][coluna - 1] = valor

        self.solver.delete()

        return tabuleiro

    #Exibe o tabuleiro
    @staticmethod
    def imprimir_tabuleiro_inicial(casas_preenchidas):
        tabuleiro = [[0 for _ in range(9)] for _ in range(9)]

        for casa in casas_preenchidas:
            valor, local_linha, local_coluna, quadrante_linha, quadrante_coluna = map(int, casa.split("_"))

            linha = local_linha + (3 * (quadrante_linha - 1))
            coluna = local_coluna + (3 * (quadrante_coluna - 1))

            tabuleiro[linha - 1][coluna - 1] = valor

        SudokuSolver.imprimir(tabuleiro)

    @staticmethod
    def imprimir(tabuleiro):

        if tabuleiro is None:
            return

        for i, linha in enumerate(tabuleiro):

            if i % 3 == 0 and i != 0:
                print("-" * 21)

            for j, valor in enumerate(linha):

                if j % 3 == 0 and j != 0:
                    print("|", end=" ")

                print(valor, end=" ")

            print()

if __name__ == "__main__":
    #Aplicando:
    nao_pode = [
        '5_1_1_1_1', '3_1_2_1_1', '6_2_1_1_1',
        '9_3_2_1_1', '8_3_3_1_1'
    ]
    nao_pode.extend(['7_1_2_1_2', '1_2_1_1_2', '9_2_2_1_2', '5_2_3_1_2'])
    nao_pode.extend(['6_3_2_1_3'])
    nao_pode.extend(['8_1_1_2_1', '4_2_1_2_1', '7_3_1_2_1'])
    nao_pode.extend(['6_1_2_2_2', '8_2_1_2_2', '3_2_3_2_2', '2_3_2_2_2'])
    nao_pode.extend(['3_1_3_2_3', '1_2_3_2_3', '6_3_3_2_3'])
    nao_pode.extend(['6_1_2_3_1'])
    nao_pode.extend(['4_2_1_3_2', '1_2_2_3_2', '9_2_3_3_2', '8_3_2_3_2'])
    nao_pode.extend(['2_1_1_3_3', '8_1_2_3_3', '5_2_3_3_3', '7_3_2_3_3', '9_3_3_3_3'])

    casas = nao_pode

    print("Sudoku inicial:")
    SudokuSolver.imprimir_tabuleiro_inicial(casas)

    sudoku = SudokuSolver(casas)

    solucao = sudoku.resolver()

    print()

    print("Sudoku final:")
    SudokuSolver.imprimir(solucao)
#Jordan
