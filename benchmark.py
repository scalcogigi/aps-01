import csv
import time
import tracemalloc
import multiprocessing
import matplotlib.pyplot as plt

from map_generator import generate_map
from metrics import (
    breadth_first_search,
    depth_first_search,
    iterative_deepening_search,
)

# ==========================================================
# Configuração
# ==========================================================

REPETITIONS = 5

ALGORITHMS = {
    "BL": breadth_first_search,
    "BP": depth_first_search,
    "BPI": iterative_deepening_search,
}

# ==========================================================
# Função auxiliar de parada
# ==========================================================

def execute_algorithm(algorithm, board, queue):
    """
    Executa o algoritmo em um processo separado.
    """

    tracemalloc.start()

    start_time = time.perf_counter()

    try:
        result = algorithm(board)
        success = result is not None

    except Exception as error:
        print(error)
        success = False

    elapsed_time = time.perf_counter() - start_time

    _, peak_memory = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    queue.put({
        "time": elapsed_time,
        "memory": peak_memory,
        "success": success,
        "timeout": False,
        "expanded_nodes": 0,
    })


# ==========================================================
# Execução de um algoritmo
# ==========================================================


MAX_TIME = 10


def run_algorithm(algorithm, board):

    print(f"      Iniciando {algorithm.__name__}")

    queue = multiprocessing.Queue()

    process = multiprocessing.Process(
        target=execute_algorithm,
        args=(algorithm, board, queue),
    )

    start_time = time.perf_counter()

    process.start()

    # espera no máximo MAX_TIME segundos
    process.join(MAX_TIME)

    # ainda está executando?
    if process.is_alive():

        process.terminate()
        process.join()

        elapsed_time = time.perf_counter() - start_time

        print(
            f"      TIMEOUT "
            f"({elapsed_time:.3f}s)"
        )

        return {
            "time": elapsed_time,
            "memory": 0,
            "success": False,
            "timeout": True,
            "expanded_nodes": 0,
        }

    execution = queue.get()

    print(
        f"      Finalizado "
        f"({execution['time']:.3f}s | "
        f"{execution['memory'] / 1024:.1f} KB)"
    )

    return execution

# ==========================================================
# Benchmark de um tamanho
# ==========================================================

def benchmark_size(size):
    """
    Executa o benchmark de um tamanho específico de mapa.
    """

    results = []

    for algorithm_name, algorithm in ALGORITHMS.items():
        print(f"\nAlgoritmo: {algorithm_name}")

        times = []
        memories = []
        expanded = []

        successes = 0
        timeout = False
        

        for repetition in range(REPETITIONS):

            board = generate_map(
                size=size,
                seed=repetition,
            )

            f"   Repetição {repetition + 1}/{REPETITIONS}...",


            execution = run_algorithm(
                algorithm,
                board,
            )

            print(f"OK ({execution['time']:.3f}s)")

            times.append(execution["time"])
            memories.append(execution["memory"])
            expanded.append(execution["expanded_nodes"])

            if execution["success"]:
                successes += 1

            if execution["timeout"]:
                timeout = True

        results.append({
            "algorithm": algorithm_name,
            "size": size,
            "time": sum(times) / len(times),
            "memory": sum(memories) / len(memories),
            "expanded_nodes": sum(expanded) / len(expanded),
            "success_rate": successes / REPETITIONS,
            "timeout": timeout,
        })

        print(
    f"Resumo {algorithm_name}: "
    f"tempo={sum(times)/len(times):.3f}s | "
    f"memória={sum(memories)/len(memories)/1024:.1f} KB | "
    f"sucesso={successes}/{REPETITIONS}"
)

    return results


# ==========================================================
# Benchmark completo
# ==========================================================


def benchmark_all(minimum_size=2,
                  maximum_size=30):

    all_results = []

    for size in range(
            minimum_size,
            maximum_size + 1):

        print("\n" + "=" * 50)
        print(
            f"[{time.strftime('%H:%M:%S')}] "
            f"Mapa {size}x{size}"
        )
        print("=" * 50)

        size_results = benchmark_size(size)

        all_results.extend(size_results)

        # salva resultados parciais
        save_results(all_results)

        # atualiza os gráficos parciais
        plot_time(all_results)
        plot_memory(all_results)

    return all_results


# ==========================================================
# CSV
# ==========================================================

def save_results(results,
                 filename="results.csv"):

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "algorithm",
                "size",
                "time",
                "memory",
                "expanded_nodes",
                "success_rate",
                "timeout",
            ],
        )

        writer.writeheader()

        writer.writerows(results)

    print("CSV salvo.")


# ==========================================================
# Tempo
# ==========================================================

def plot_time(results):

    plt.figure(figsize=(10, 6))

    algorithms = ["BL", "BP", "BPI"]

    for algorithm in algorithms:

        data = [
            r for r in results
            if (
                r["algorithm"] == algorithm
                and not r["timeout"]
            )
        ]

        if not data:
            continue

        plt.plot(
            [r["size"] for r in data],
            [r["time"] for r in data],
            marker="o",
            linewidth=2,
            label=algorithm,
        )

    plt.title(
        "Comparação do tempo médio de execução"
    )

    plt.xlabel(
        "Dimensão do mapa (N × N)"
    )

    plt.ylabel(
        "Tempo médio (segundos)"
    )

    plt.xticks(
        range(2, 31)
    )

    plt.grid(
        True,
        linestyle="--",
        alpha=0.5,
    )

    plt.legend(
        title="Algoritmo"
    )

    plt.tight_layout()

    plt.savefig(
        "time.png",
        dpi=300,
    )

    plt.close()

# ==========================================================
# Memória
# ==========================================================


def plot_memory(results):

    plt.figure(figsize=(10, 6))

    algorithms = ["BL", "BP", "BPI"]

    for algorithm in algorithms:

        data = [
            r for r in results
            if (
                r["algorithm"] == algorithm
                and not r["timeout"]
            )
        ]

        if not data:
            continue

        plt.plot(
            [r["size"] for r in data],
            [
                r["memory"] / (1024 * 1024)
                for r in data
            ],
            marker="o",
            linewidth=2,
            label=algorithm,
        )

    plt.title(
        "Comparação do pico médio de memória"
    )

    plt.xlabel(
        "Dimensão do mapa (N × N)"
    )

    plt.ylabel(
        "Pico médio de memória (MB)"
    )

    plt.xticks(
        range(2, 31)
    )

    plt.grid(
        True,
        linestyle="--",
        alpha=0.5,
    )

    plt.legend(
        title="Algoritmo"
    )

    plt.tight_layout()

    plt.savefig(
        "memory.png",
        dpi=300,
    )

    plt.close()


# ==========================================================
# Main
# ==========================================================


def main():

    results = benchmark_all(
        minimum_size=2,
        maximum_size=30,
    )

    save_results(results)

    plot_time(results)

    plot_memory(results)


if __name__ == "__main__":
    main()