# APS 1 — IA e Robótica

Comparação experimental dos algoritmos de busca em largura (BL), busca em profundidade (BP) e busca em profundidade iterativa (BPI) aplicados ao problema do aspirador de pó.

## Problema

O robô inicia na posição `(0,0)` de um mapa quadrado e deve:

1. navegar pelo ambiente desviando de obstáculos;
2. limpar todas as células sujas;
3. retornar à posição inicial `(0,0)`.

Os mapas possuem dimensões entre `2x2` e `30x30`. Aproximadamente 50% das posições disponíveis contêm sujeira ou obstáculos.

## Algoritmos

São comparados:

- **BL** — Busca em Largura;
- **BP** — Busca em Profundidade, com profundidade máxima de 50;
- **BPI** — Busca em Profundidade Iterativa, limitada a 25 níveis.

As buscas utilizam poda geral (`pruning="general"`).

## Metodologia

Para cada dimensão são gerados 5 mapas utilizando as mesmas seeds para todos os algoritmos.

Para cada execução são medidos:

- tempo de execução;
- pico de memória;
- sucesso ou falha da busca;
- ocorrência de timeout.

O tempo máximo permitido por execução é de 10 segundos.

Os resultados são armazenados em `results.csv` e utilizados para gerar os gráficos de tempo e memória.

## Estrutura

- `map_generator.py`: gera os mapas aleatórios e reproduzíveis;
- `vacuum_world.py`: define os estados, ações e condição objetivo do problema;
- `metrics.py`: configura e executa BL, BP e BPI;
- `benchmark.py`: executa os experimentos, coleta métricas e gera os gráficos.

## Execução

```bash
python benchmark.py