# Bio-Inspired Systems (BIS) Lab

Simple, self-contained Python implementations of 7 bio-inspired optimization algorithms applied to real-life problems using only the Python standard library. Each script accepts interactive user input with built-in sample defaults (press **Enter** at any prompt to use the default value).

## Algorithms Included

| Sl. No. | Algorithm | File | Real-Life Application |
|---:|---|---|---|
| 1 | Genetic Algorithm (GA) | [`01_genetic_algorithm.py`](01_genetic_algorithm.py) | Employee shift scheduling to minimize labour costs |
| 2 | Particle Swarm Optimization (PSO) | [`02_particle_swarm_optimization.py`](02_particle_swarm_optimization.py) | Mobile network tower placement to maximize coverage |
| 3 | Ant Colony Optimization (ACO) | [`03_ant_colony_optimization.py`](03_ant_colony_optimization.py) | Shortest delivery vehicle route (TSP) |
| 4 | Cuckoo Search (CS) | [`04_cuckoo_search.py`](04_cuckoo_search.py) | Delivery warehouse placement to minimize travel distance |
| 5 | Grey Wolf Optimizer (GWO) | [`05_grey_wolf_optimizer.py`](05_grey_wolf_optimizer.py) | Shortest delivery route to reduce transportation costs |
| 6 | Parallel Cellular Algorithm | [`06_parallel_cellular_algorithm.py`](06_parallel_cellular_algorithm.py) | Traffic signal optimization across an intersection grid |
| 7 | Gene Expression Algorithm (GEA) | [`07_gene_expression_algorithm.py`](07_gene_expression_algorithm.py) | House price prediction by evolving a pricing formula |

## How to Run

Requires Python 3.9+ (no external packages needed).

```bash
python3 01_genetic_algorithm.py
```

When prompted, enter custom parameters or press **Enter** to run with the sample defaults.
