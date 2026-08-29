from aigyminsper.search.search_algorithms import (
    BuscaLargura,
    BuscaProfundidade,
    BuscaProfundidadeIterativa,
)

from vacuum_world import VacuumWorld


# Profundidade máxima utilizada pelo BP
MAX_DEPTH = 50


def create_initial_state(board):
    """
    Cria o estado inicial do problema.

    O robô sempre inicia na posição (0,0).
    """
    return VacuumWorld(
        board=board,
        row=0,
        col=0,
        op=""
    )


def breadth_first_search(board):

    state = create_initial_state(board)

    algorithm = BuscaLargura()

    return algorithm.search(
        state,
        pruning="general",
    )


def depth_first_search(board):

    state = create_initial_state(board)

    algorithm = BuscaProfundidade()

    return algorithm.search(
        state,
        pruning="general",
        m=MAX_DEPTH,
    )


def iterative_deepening_search(board):

    state = create_initial_state(board)

    algorithm = BuscaProfundidadeIterativa()

    return algorithm.search(
        state,
        pruning="general",
    )