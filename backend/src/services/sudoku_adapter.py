from solver.solver import SudokuSolver


class SudokuAdapter:

    @staticmethod
    def converter_tabuleiro(tabuleiro: list[list[int]]) -> list[str]:
        casas = []
        for i in range(9):
            for j in range(9):
                valor = tabuleiro[i][j]
                if valor != 0:
                    quad_l = (i // 3) + 1
                    quad_c = (j // 3) + 1
                    local_l = (i % 3) + 1
                    local_c = (j % 3) + 1
                    casas.append(f"{valor}_{local_l}_{local_c}_{quad_l}_{quad_c}")
        return casas

    @classmethod
    def resolver(cls, tabuleiro: list[list[int]]) -> list[list[int]] | None:
        casas = cls.converter_tabuleiro(tabuleiro)
        sudoku = SudokuSolver(casas)
        solucao = sudoku.resolver()

        if solucao is None:
            sudoku.solver.delete()

        return solucao