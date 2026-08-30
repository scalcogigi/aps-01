from aigyminsper.search.search_algorithms import (
    BuscaLargura,
    BuscaProfundidade,
    BuscaProfundidadeIterativa,
)

from vacuum_world import VacuumWorld


# Limite técnico da Busca em Profundidade
MAX_DEPTH_BP = 50

# Limite definido pela APS para a BPI
MAX_DEPTH_BPI = 25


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
        m=MAX_DEPTH_BP,
    )


def iterative_deepening_search(board):

    state = create_initial_state(board)

    algorithm = BuscaProfundidadeIterativa()

    return algorithm.search(
        state,
        pruning="general",
        m=MAX_DEPTH_BPI,
    )