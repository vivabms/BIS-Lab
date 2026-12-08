"""Genetic Algorithm (GA) for Employee Shift Scheduling.

Optimizes employee shift assignments to minimize total labour cost
while satisfying shift coverage requirements.
"""

import random

SHIFT_NAMES = ["Morning", "Afternoon", "Night"]
BASE_SHIFT_COSTS = [400, 500, 600]
MISMATCH_PENALTY = 150
UNCOVERED_PENALTY = 2000


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def shift_name(index: int) -> str:
    return SHIFT_NAMES[index] if index < len(SHIFT_NAMES) else f"Shift {index + 1}"


def shift_cost(index: int) -> int:
    return BASE_SHIFT_COSTS[index % len(BASE_SHIFT_COSTS)]


def schedule_cost(schedule: list[int], num_shifts: int) -> int:
    """Compute total labour cost plus penalty for uncovered shifts."""
    total_cost = 0
    covered = set()
    for emp_idx, shift_idx in enumerate(schedule):
        covered.add(shift_idx)
        total_cost += shift_cost(shift_idx)
        if shift_idx != emp_idx % num_shifts:
            total_cost += MISMATCH_PENALTY

    required_coverage = min(len(schedule), num_shifts)
    missing = max(0, required_coverage - len(covered))
    return total_cost + missing * UNCOVERED_PENALTY


def tournament_selection(population: list[list[int]], costs: list[int], k: int = 3) -> list[int]:
    candidates = random.sample(list(zip(population, costs)), k=min(k, len(population)))
    return min(candidates, key=lambda item: item[1])[0][:]


def crossover(parent1: list[int], parent2: list[int], rate: float = 0.8) -> tuple[list[int], list[int]]:
    if random.random() < rate and len(parent1) > 1:
        point = random.randint(1, len(parent1) - 1)
        return parent1[:point] + parent2[point:], parent2[:point] + parent1[point:]
    return parent1[:], parent2[:]


def mutate(schedule: list[int], num_shifts: int, rate: float = 0.15) -> list[int]:
    return [
        random.randrange(num_shifts) if random.random() < rate else shift
        for shift in schedule
    ]


def main():
    print("=== Genetic Algorithm: Employee Shift Scheduling ===\n")

    # Input employees, shifts, population size, and generations
    num_employees = max(1, get_input("Enter number of employees", 3, int))
    num_shifts = max(1, get_input("Enter number of shifts", 3, int))
    pop_size = max(2, get_input("Enter population size", 20, int))
    generations = max(1, get_input("Enter generations", 100, int))

    # Initialize random schedules
    population = [
        [random.randrange(num_shifts) for _ in range(num_employees)]
        for _ in range(pop_size)
    ]

    best_schedule = population[0][:]
    best_cost = schedule_cost(best_schedule, num_shifts)

    # Evolve schedules across generations
    for gen in range(1, generations + 1):
        costs = [schedule_cost(ind, num_shifts) for ind in population]

        for ind, cost in zip(population, costs):
            if cost < best_cost:
                best_cost = cost
                best_schedule = ind[:]

        # Elitism: preserve best schedule
        new_population = [best_schedule[:]]
        while len(new_population) < pop_size:
            p1 = tournament_selection(population, costs)
            p2 = tournament_selection(population, costs)
            c1, c2 = crossover(p1, p2)
            new_population.append(mutate(c1, num_shifts))
            if len(new_population) < pop_size:
                new_population.append(mutate(c2, num_shifts))

        population = new_population

        if gen == 1 or gen % 20 == 0 or gen == generations:
            print(f"Generation {gen:3d} | Best Cost = Rs. {best_cost}")

    print("\nOptimized schedule:")
    for emp_idx, shift_idx in enumerate(best_schedule, start=1):
        print(f"Employee {emp_idx}: {shift_name(shift_idx)}")

    print(f"\nMinimum cost: Rs. {best_cost}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Genetic Algorithm: Employee Shift Scheduling ===

Enter number of employees [default 3]:
Enter number of shifts [default 3]:
Enter population size [default 20]:
Enter generations [default 100]:
Generation   1 | Best Cost = Rs. 1500
Generation  20 | Best Cost = Rs. 1500
Generation  40 | Best Cost = Rs. 1500
Generation  60 | Best Cost = Rs. 1500
Generation  80 | Best Cost = Rs. 1500
Generation 100 | Best Cost = Rs. 1500

Optimized schedule:
Employee 1: Morning
Employee 2: Afternoon
Employee 3: Night

Minimum cost: Rs. 1500
"""
