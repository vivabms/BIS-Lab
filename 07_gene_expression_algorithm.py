"""Optimization via Gene Expression Algorithm (GEA).

Translates binary genetic sequences into real-valued solutions to minimize f(x, y) = (x - 2)^2 + (y + 3)^2.
"""

import random


# 1. Define the Problem
def objective_function(x: float, y: float) -> float:
    """Function to minimize: f(x, y) = (x - 2)^2 + (y + 3)^2 (min at (2, -3) -> 0)."""
    return (x - 2.0) ** 2 + (y + 3.0) ** 2


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


# 8. Gene Expression: Translate genetic sequence into functional solution
def express_gene(sequence: list[int], low: float = -10.0, high: float = 10.0) -> tuple[float, float]:
    """Decode binary gene sequence into two real numbers (x, y) in [low, high]."""
    half = len(sequence) // 2
    max_val = (1 << half) - 1

    x_bits = sequence[:half]
    y_bits = sequence[half:]

    x_int = int("".join(map(str, x_bits)), 2)
    y_int = int("".join(map(str, y_bits)), 2)

    x = low + (x_int / max_val) * (high - low)
    y = low + (y_int / max_val) * (high - low)
    return x, y


def tournament_selection(population, fitnesses, k: int = 3):
    selected = random.sample(list(zip(population, fitnesses)), k=min(k, len(population)))
    return min(selected, key=lambda item: item[1])[0][:]


def crossover(p1: list[int], p2: list[int], rate: float) -> tuple[list[int], list[int]]:
    if random.random() < rate and len(p1) > 1:
        pt = random.randint(1, len(p1) - 1)
        return p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]
    return p1[:], p2[:]


def mutate(seq: list[int], rate: float) -> list[int]:
    return [1 - bit if random.random() < rate else bit for bit in seq]


def main():
    print("=== Gene Expression Algorithm (GEA) ===")
    print("Minimizing f(x, y) = (x - 2)^2 + (y + 3)^2\n")

    # 2. Initialize Parameters
    pop_size = get_input("Enter population size", 20, int)
    num_genes = get_input("Enter number of genes (even number, e.g. 16)", 16, int)
    if num_genes < 4:
        num_genes = 4
    if num_genes % 2 != 0:
        num_genes += 1
    mutation_rate = get_input("Enter mutation rate (0-1)", 0.05, float)
    crossover_rate = get_input("Enter crossover rate (0-1)", 0.8, float)
    generations = get_input("Enter number of generations", 40, int)

    # 3. Initialize Population
    population = [[random.randint(0, 1) for _ in range(num_genes)] for _ in range(pop_size)]

    best_seq = population[0][:]
    best_solution = express_gene(best_seq)
    best_fitness = objective_function(*best_solution)

    # 9. Iterate
    for gen in range(1, generations + 1):
        # 4. Evaluate Fitness (with Gene Expression)
        solutions = [express_gene(seq) for seq in population]
        fitnesses = [objective_function(x, y) for x, y in solutions]

        for seq, sol, fit in zip(population, solutions, fitnesses):
            if fit < best_fitness:
                best_fitness = fit
                best_solution = sol
                best_seq = seq[:]

        new_population = []
        while len(new_population) < pop_size:
            # 5. Selection
            p1 = tournament_selection(population, fitnesses)
            p2 = tournament_selection(population, fitnesses)

            # 6. Crossover
            c1, c2 = crossover(p1, p2, crossover_rate)

            # 7. Mutation
            c1 = mutate(c1, mutation_rate)
            c2 = mutate(c2, mutation_rate)

            new_population.append(c1)
            if len(new_population) < pop_size:
                new_population.append(c2)

        population = new_population

        if gen == 1 or gen % 10 == 0 or gen == generations:
            print(
                f"Generation {gen:3d} | Expressed (x, y) = ({best_solution[0]:.6f}, {best_solution[1]:.6f}) "
                f"| Best f(x, y) = {best_fitness:.6f}"
            )

    # 10. Output the Best Solution
    print("\n--- Best Solution Found ---")
    print(f"Best Genetic Sequence: {''.join(map(str, best_seq))}")
    print(f"Expressed Solution (x, y) = ({best_solution[0]:.6f}, {best_solution[1]:.6f})")
    print(f"f(x, y) = {best_fitness:.6f}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Gene Expression Algorithm (GEA) ===
Minimizing f(x, y) = (x - 2)^2 + (y + 3)^2

Enter population size [default 20]:
Enter number of genes (even number, e.g. 16) [default 16]:
Enter mutation rate (0-1) [default 0.05]:
Enter crossover rate (0-1) [default 0.8]:
Enter number of generations [default 40]:
Generation   1 | Expressed (x, y) = (2.941176, -1.137255) | Best f(x, y) = 4.355632
Generation  10 | Expressed (x, y) = (2.078431, -3.333333) | Best f(x, y) = 0.117263
Generation  20 | Expressed (x, y) = (2.078431, -3.019608) | Best f(x, y) = 0.006536
Generation  30 | Expressed (x, y) = (2.000000, -3.019608) | Best f(x, y) = 0.000384
Generation  40 | Expressed (x, y) = (2.000000, -3.019608) | Best f(x, y) = 0.000384

--- Best Solution Found ---
Best Genetic Sequence: 1001100101011001
Expressed Solution (x, y) = (2.000000, -3.019608)
f(x, y) = 0.000384
"""
