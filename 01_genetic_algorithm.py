"""Genetic Algorithm (GA) for Function Optimization.

Finds the maximum of f(x) = -x^2 + 10x on a user-specified interval.
"""

import random


# 1. Define the Problem
def fitness_function(x: float) -> float:
    """Objective function to maximize: f(x) = -x^2 + 10x (max at x = 5, f(5) = 25)."""
    return -(x ** 2) + 10 * x


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def tournament_selection(population, fitnesses, k: int = 3):
    selected = random.sample(list(zip(population, fitnesses)), k=min(k, len(population)))
    return max(selected, key=lambda item: item[1])[0]


def crossover(parent1: float, parent2: float, crossover_rate: float) -> tuple[float, float]:
    if random.random() < crossover_rate:
        alpha = random.random()
        child1 = alpha * parent1 + (1 - alpha) * parent2
        child2 = alpha * parent2 + (1 - alpha) * parent1
        return child1, child2
    return parent1, parent2


def mutate(individual: float, mutation_rate: float, low: float, high: float) -> float:
    if random.random() < mutation_rate:
        step = (high - low) * 0.1
        individual += random.uniform(-step, step)
        individual = max(low, min(high, individual))
    return individual


def main():
    print("=== Genetic Algorithm for Function Optimization ===")
    print("Maximizing f(x) = -x^2 + 10x\n")

    # 2. Initialize Parameters
    pop_size = get_input("Enter population size", 20, int)
    mutation_rate = get_input("Enter mutation rate (0-1)", 0.1, float)
    crossover_rate = get_input("Enter crossover rate (0-1)", 0.8, float)
    generations = get_input("Enter number of generations", 30, int)
    low = get_input("Enter lower bound of x", 0.0, float)
    high = get_input("Enter upper bound of x", 10.0, float)

    # 3. Create Initial Population
    population = [random.uniform(low, high) for _ in range(pop_size)]

    best_individual = population[0]
    best_fitness = fitness_function(best_individual)

    # 8. Iteration across generations
    for gen in range(1, generations + 1):
        # 4. Evaluate Fitness
        fitnesses = [fitness_function(ind) for ind in population]

        for ind, fit in zip(population, fitnesses):
            if fit > best_fitness:
                best_fitness = fit
                best_individual = ind

        new_population = []
        while len(new_population) < pop_size:
            # 5. Selection
            p1 = tournament_selection(population, fitnesses)
            p2 = tournament_selection(population, fitnesses)

            # 6. Crossover
            c1, c2 = crossover(p1, p2, crossover_rate)

            # 7. Mutation
            c1 = mutate(c1, mutation_rate, low, high)
            c2 = mutate(c2, mutation_rate, low, high)

            new_population.append(c1)
            if len(new_population) < pop_size:
                new_population.append(c2)

        population = new_population
        if gen == 1 or gen % 5 == 0 or gen == generations:
            print(f"Generation {gen:3d} | Best x = {best_individual:.6f} | Best f(x) = {best_fitness:.6f}")

    # 9. Output the Best Solution
    print("\n--- Best Solution Found ---")
    print(f"x = {best_individual:.6f}")
    print(f"f(x) = {best_fitness:.6f}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Genetic Algorithm for Function Optimization ===
Maximizing f(x) = -x^2 + 10x

Enter population size [default 20]:
Enter mutation rate (0-1) [default 0.1]:
Enter crossover rate (0-1) [default 0.8]:
Enter number of generations [default 30]:
Enter lower bound of x [default 0.0]:
Enter upper bound of x [default 10.0]:
Generation   1 | Best x = 4.788323 | Best f(x) = 24.955193
Generation   5 | Best x = 4.994960 | Best f(x) = 24.999975
Generation  10 | Best x = 4.994960 | Best f(x) = 24.999975
Generation  15 | Best x = 4.994960 | Best f(x) = 24.999975
Generation  20 | Best x = 4.994960 | Best f(x) = 24.999975
Generation  25 | Best x = 4.994960 | Best f(x) = 24.999975
Generation  30 | Best x = 4.994960 | Best f(x) = 24.999975

--- Best Solution Found ---
x = 4.994960
f(x) = 24.999975
"""
