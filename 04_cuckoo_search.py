"""Cuckoo Search (CS) for Function Optimization.

Uses Lévy flights to minimize f(x, y) = (x - 3)^2 + (y + 2)^2.
"""

import math
import random


# 1. Define the Problem
def objective_function(pos: list[float]) -> float:
    """Function to minimize: f(x, y) = (x - 3)^2 + (y + 2)^2 (min at (3, -2) -> 0)."""
    return (pos[0] - 3.0) ** 2 + (pos[1] + 2.0) ** 2


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def levy_flight(dims: int, beta: float = 1.5) -> list[float]:
    """Generate a Lévy flight step using Mantegna's algorithm."""
    sigma_u = (
        math.gamma(1 + beta)
        * math.sin(math.pi * beta / 2)
        / (math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2)))
    ) ** (1 / beta)

    steps = []
    for _ in range(dims):
        u = random.gauss(0, sigma_u)
        v = random.gauss(0, 1)
        step = u / (abs(v) ** (1 / beta))
        steps.append(step)
    return steps


def main():
    print("=== Cuckoo Search (CS) Optimization ===")
    print("Minimizing f(x, y) = (x - 3)^2 + (y + 2)^2\n")

    # 2. Initialize Parameters
    num_nests = get_input("Enter number of nests", 20, int)
    pa = get_input("Enter discovery probability (pa, 0-1)", 0.25, float)
    iterations = get_input("Enter number of iterations", 50, int)

    bounds = (-10.0, 10.0)
    dims = 2

    # 3. Initialize Population
    nests = [[random.uniform(*bounds) for _ in range(dims)] for _ in range(num_nests)]
    # 4. Evaluate Fitness
    fitness = [objective_function(nest) for nest in nests]

    best_idx = min(range(num_nests), key=lambda i: fitness[i])
    best_nest = nests[best_idx][:]
    best_fitness = fitness[best_idx]

    # 7. Iterate
    for it in range(1, iterations + 1):
        # 5. Generate New Solutions via Lévy flights
        for i in range(num_nests):
            step = levy_flight(dims)
            candidate = [
                max(bounds[0], min(bounds[1], nests[i][d] + 0.1 * step[d] * (nests[i][d] - best_nest[d])))
                for d in range(dims)
            ]
            cand_fit = objective_function(candidate)
            j = random.randrange(num_nests)
            if cand_fit < fitness[j]:
                nests[j] = candidate
                fitness[j] = cand_fit

        # 6. Abandon Worst Nests
        num_abandon = max(1, int(pa * num_nests))
        worst_indices = sorted(range(num_nests), key=lambda i: fitness[i], reverse=True)[:num_abandon]
        for idx in worst_indices:
            nests[idx] = [random.uniform(*bounds) for _ in range(dims)]
            fitness[idx] = objective_function(nests[idx])

        curr_best_idx = min(range(num_nests), key=lambda i: fitness[i])
        if fitness[curr_best_idx] < best_fitness:
            best_fitness = fitness[curr_best_idx]
            best_nest = nests[curr_best_idx][:]

        if it == 1 or it % 10 == 0 or it == iterations:
            print(
                f"Iteration {it:3d} | Best Nest = ({best_nest[0]:.6f}, {best_nest[1]:.6f}) "
                f"| Best f(x, y) = {best_fitness:.6f}"
            )

    # 8. Output the Best Solution
    print("\n--- Best Solution Found ---")
    print(f"Position (x, y) = ({best_nest[0]:.6f}, {best_nest[1]:.6f})")
    print(f"f(x, y) = {best_fitness:.6f}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Cuckoo Search (CS) Optimization ===
Minimizing f(x, y) = (x - 3)^2 + (y + 2)^2

Enter number of nests [default 20]:
Enter discovery probability (pa, 0-1) [default 0.25]:
Enter number of iterations [default 50]:
Iteration   1 | Best Nest = (4.712487, -5.344710) | Best f(x, y) = 14.119698
Iteration  10 | Best Nest = (2.616851, -2.467380) | Best f(x, y) = 0.365247
Iteration  20 | Best Nest = (3.063410, -2.187506) | Best f(x, y) = 0.039179
Iteration  30 | Best Nest = (3.063410, -2.187506) | Best f(x, y) = 0.039179
Iteration  40 | Best Nest = (3.063410, -2.187506) | Best f(x, y) = 0.039179
Iteration  50 | Best Nest = (3.063410, -2.187506) | Best f(x, y) = 0.039179

--- Best Solution Found ---
Position (x, y) = (3.063410, -2.187506)
f(x, y) = 0.039179
"""
