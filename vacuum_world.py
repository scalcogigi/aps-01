from copy import deepcopy

from aigyminsper.search.graph import State
from map_generator import Cell


class VacuumWorld(State):
    """
    Mundo do aspirador para mapas NxN.
    O robô inicia em qualquer posição e deve limpar todas
    as células sujas, desviando dos obstáculos.
    """

    def __init__(self, board, row=0, col=0, op=""):
        super().__init__(op)

        self.board = board
        self.row = row
        self.col = col

        self.rows = len(self.board)
        self.cols = len(self.board[0])

    # ---------------------------------------------------------
    # Geração dos sucessores
    # ---------------------------------------------------------

    def successors(self):

        successors = []

        directions = [
            (-1, 0, "ir cima"),
            (1, 0, "ir baixo"),
            (0, -1, "ir esquerda"),
            (0, 1, "ir direita"),
        ]

        for dr, dc, action in directions:

            new_row = self.row + dr
            new_col = self.col + dc

            if (
                0 <= new_row < self.rows
                and
                0 <= new_col < self.cols
                and
                self.board[new_row][new_col] != Cell.OBSTACLE
            ):

                successors.append(
                VacuumWorld(
                    self.board,
                    new_row,
                    new_col,
                    action,
                )
            )

        # ação limpar

        if self.board[self.row][self.col] == Cell.DIRT:

            new_board = deepcopy(self.board)

            new_board[self.row][self.col] = Cell.EMPTY

            successors.append(
                VacuumWorld(
                    new_board,
                    self.row,
                    self.col,
                    "limpar",
                )
            )

        return successors

    # ---------------------------------------------------------
    # Estado meta
    # ---------------------------------------------------------

    def is_goal(self):

        for row in self.board:
            for cell in row:
                if cell == Cell.DIRT:
                    return False

        return self.row == 0 and self.col == 0

    # ---------------------------------------------------------

    def description(self):

        return "Vacuum World genérico"

    # ---------------------------------------------------------

    def cost(self):

        return 1

    # ---------------------------------------------------------

    def env(self):

        board = tuple(
            tuple(cell.value for cell in row)
            for row in self.board
        )

        return (
            self.row,
            self.col,
            board,
        )

    # ---------------------------------------------------------

    def __str__(self):

        return (
            f"Posição ({self.row},{self.col})"
        )