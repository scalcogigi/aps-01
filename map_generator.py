import random
from enum import Enum

class Cell(Enum):
    EMPTY = 0
    DIRT = 1
    OBSTACLE = 2


def generate_map(size: int,
                 dirty_obstacle_ratio: float = 0.5,
                 obstacle_ratio: float = 0.2,
                 seed: int | None = None):
    """
    Gera um mapa quadrado.

    Args:
        size: dimensão do mapa (NxN)
        dirty_obstacle_ratio: porcentagem total de células ocupadas
                              por sujeira + obstáculos.
        obstacle_ratio: porcentagem dos ocupados que serão obstáculos.
                        Ex.: 0.2 -> 20% obstáculos e 80% sujeira.
        seed: semente para reprodução dos experimentos.

    Returns:
        Lista de listas representando o mapa.
    """

    if seed is not None:
        random.seed(seed)

    board = [[Cell.EMPTY for _ in range(size)] for _ in range(size)]

    total_cells = size * size

    # nunca contamos a posição inicial
    usable = total_cells - 1

    occupied = int(usable * dirty_obstacle_ratio)

    obstacles = int(occupied * obstacle_ratio)
    dirt = occupied - obstacles

    positions = [
        (i, j)
        for i in range(size)
        for j in range(size)
        if not (i == 0 and j == 0)
    ]

    random.shuffle(positions)

    for i, j in positions[:obstacles]:
        board[i][j] = Cell.OBSTACLE

    for i, j in positions[obstacles:obstacles + dirt]:
        board[i][j] = Cell.DIRT

    return board

def print_map(board):
    symbols = {
        Cell.EMPTY: ".",
        Cell.DIRT: "*",
        Cell.OBSTACLE: "#"
    }

    for row in board:
        print(" ".join(symbols[cell] for cell in row))

if __name__ == "__main__":
    board = generate_map(6, seed=42)
    print_map(board)