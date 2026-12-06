"""Grey Wolf Optimizer (GWO) for Function Optimization.

Mimics alpha, beta, delta, and omega wolf hierarchy to minimize f(x, y) = (x - 1)^2 + (y - 4)^2.
"""

import random


# 1. Define the Problem
def objective_function(pos: list[float]) -> float:
    """Function to minimize: f(x, y) = (x - 1)^2 + (y - 4)^2 (min at (1, 4) -> 0)."""
    return (pos[0] - 1.0) ** 2 + (pos[1] - 4.0) ** 2


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def main():
    print("=== Grey Wolf Optimizer (GWO) ===")
    print("Minimizing f(x, y) = (x - 1)^2 + (y - 4)^2\n")

    # 2. Initialize Parameters
    num_wolves = max(3, get_input("Enter number of wolves (min 3)", 20, int))
    iterations = get_input("Enter number of iterations", 50, int)

    bounds = (-10.0, 10.0)
    dims = 2

    # 3. Initialize Population
    wolves = [[random.uniform(*bounds) for _ in range(dims)] for _ in range(num_wolves)]

    alpha_pos, beta_pos, delta_pos = [0.0, 0.0], [0.0, 0.0], [0.0, 0.0]
    alpha_score = beta_score = delta_score = float("inf")

    # 6. Iterate
    for it in range(1, iterations + 1):
        # 4. Evaluate Fitness and update Alpha, Beta, Delta
        for wolf in wolves:
            fitness = objective_function(wolf)
            if fitness < alpha_score:
                delta_score, delta_pos = beta_score, beta_pos[:]
                beta_score, beta_pos = alpha_score, alpha_pos[:]
                alpha_score, alpha_pos = fitness, wolf[:]
            elif fitness < beta_score:
                delta_score, delta_pos = beta_score, beta_pos[:]
                beta_score, beta_pos = fitness, wolf[:]
            elif fitness < delta_score:
                delta_score, delta_pos = fitness, wolf[:]

        a = 2.0 - 2.0 * (it / iterations)

        # 5. Update Positions
        for i in range(num_wolves):
            for d in range(dims):
                r1, r2 = random.random(), random.random()
                A1 = 2 * a * r1 - a
                C1 = 2 * r2
                D_alpha = abs(C1 * alpha_pos[d] - wolves[i][d])
                X1 = alpha_pos[d] - A1 * D_alpha

                r1, r2 = random.random(), random.random()
                A2 = 2 * a * r1 - a
                C2 = 2 * r2
                D_beta = abs(C2 * beta_pos[d] - wolves[i][d])
                X2 = beta_pos[d] - A2 * D_beta

                r1, r2 = random.random(), random.random()
                A3 = 2 * a * r1 - a
                C3 = 2 * r2
                D_delta = abs(C3 * delta_pos[d] - wolves[i][d])
                X3 = delta_pos[d] - A3 * D_delta

                wolves[i][d] = max(bounds[0], min(bounds[1], (X1 + X2 + X3) / 3.0))

        if it == 1 or it % 10 == 0 or it == iterations:
            print(
                f"Iteration {it:3d} | Alpha = ({alpha_pos[0]:.6f}, {alpha_pos[1]:.6f}) "
                f"| Best f(x, y) = {alpha_score:.6f}"
            )

    # 7. Output the Best Solution
    print("\n--- Best Solution Found ---")
    print(f"Position (x, y) = ({alpha_pos[0]:.6f}, {alpha_pos[1]:.6f})")
    print(f"f(x, y) = {alpha_score:.6f}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Grey Wolf Optimizer (GWO) ===
Minimizing f(x, y) = (x - 1)^2 + (y - 4)^2

Enter number of wolves (min 3) [default 20]:
Enter number of iterations [default 50]:
Iteration   1 | Alpha = (-1.256749, 4.246943) | Best f(x, y) = 5.153896
Iteration  10 | Alpha = (1.077547, 4.032093) | Best f(x, y) = 0.007043
Iteration  20 | Alpha = (1.060508, 4.025413) | Best f(x, y) = 0.004307
Iteration  30 | Alpha = (0.980271, 3.990376) | Best f(x, y) = 0.000482
Iteration  40 | Alpha = (1.006528, 3.983819) | Best f(x, y) = 0.000304
Iteration  50 | Alpha = (1.001373, 3.998141) | Best f(x, y) = 0.000005

--- Best Solution Found ---
Position (x, y) = (1.001373, 3.998141)
f(x, y) = 0.000005
"""
