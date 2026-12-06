# Bio-Inspired Systems (BIS) Lab

Simple, self-contained Python implementations of 7 bio-inspired optimization algorithms using only the Python standard library. Each script accepts interactive user input with built-in sample defaults (press **Enter** at any prompt to use the default value).

## Algorithms Included

| Sl. No. | Algorithm | File | Problem Solved |
|---:|---|---|---|
| 1 | Genetic Algorithm (GA) | [`01_genetic_algorithm.py`](01_genetic_algorithm.py) | Maximize $f(x) = -x^2 + 10x$ |
| 2 | Particle Swarm Optimization (PSO) | [`02_particle_swarm_optimization.py`](02_particle_swarm_optimization.py) | Minimize $f(x, y) = x^2 + y^2$ |
| 3 | Ant Colony Optimization (ACO) | [`03_ant_colony_optimization.py`](03_ant_colony_optimization.py) | Traveling Salesman Problem (TSP) |
| 4 | Cuckoo Search (CS) | [`04_cuckoo_search.py`](04_cuckoo_search.py) | Minimize $f(x, y) = (x - 3)^2 + (y + 2)^2$ |
| 5 | Grey Wolf Optimizer (GWO) | [`05_grey_wolf_optimizer.py`](05_grey_wolf_optimizer.py) | Minimize $f(x, y) = (x - 1)^2 + (y - 4)^2$ |
| 6 | Parallel Cellular Algorithm | [`06_parallel_cellular_algorithm.py`](06_parallel_cellular_algorithm.py) | Minimize $f(x, y) = x^2 + y^2$ on a 2D parallel grid |
| 7 | Gene Expression Algorithm (GEA) | [`07_gene_expression_algorithm.py`](07_gene_expression_algorithm.py) | Minimize $f(x, y) = (x - 2)^2 + (y + 3)^2$ |

## How to Run

Requires Python 3.9+ (no external packages needed).

```bash
python3 01_genetic_algorithm.py
```

When prompted, enter custom parameters or press **Enter** to run with the sample defaults.
