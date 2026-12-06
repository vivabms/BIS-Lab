"""Parallel Cellular Algorithm for Function Optimization.

Uses a 2D cellular grid with parallel state updates to minimize f(x, y) = x^2 + y^2.
"""

from concurrent.futures import ThreadPoolExecutor
import random


# 1. Define the Problem
def objective_function(pos: list[float]) -> float:
    """Sphere function to minimize: f(x, y) = x^2 + y^2 (min at (0, 0) -> 0)."""
    return pos[0] ** 2 + pos[1] ** 2


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def get_neighbors(r: int, c: int, rows: int, cols: int, neighborhood: str) -> list[tuple[int, int]]:
    offsets = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if neighborhood == "moore":
        offsets += [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    return [((r + dr) % rows, (c + dc) % cols) for dr, dc in offsets]


def update_cell(args):
    r, c, grid, fitness_grid, rows, cols, neighborhood, bounds = args
    neighbors = get_neighbors(r, c, rows, cols, neighborhood)
    best_nr, best_nc = min(neighbors, key=lambda rc: fitness_grid[rc[0]][rc[1]])

    current = grid[r][c]
    best_neighbor = grid[best_nr][best_nc]

    if fitness_grid[best_nr][best_nc] < fitness_grid[r][c]:
        # Move toward best neighbor with a small exploration perturbation
        new_pos = [
            max(
                bounds[0],
                min(
                    bounds[1],
                    current[d] + 0.5 * (best_neighbor[d] - current[d]) + random.uniform(-0.2, 0.2),
                ),
            )
            for d in range(2)
        ]
    else:
        # Local exploration around current cell
        new_pos = [
            max(bounds[0], min(bounds[1], current[d] + random.uniform(-0.3, 0.3)))
            for d in range(2)
        ]

    new_fit = objective_function(new_pos)
    if new_fit < fitness_grid[r][c]:
        return new_pos, new_fit
    return current[:], fitness_grid[r][c]


def main():
    print("=== Parallel Cellular Algorithm ===")
    print("Minimizing f(x, y) = x^2 + y^2\n")

    # 2. Initialize Parameters
    rows = get_input("Enter grid rows", 4, int)
    cols = get_input("Enter grid columns", 4, int)
    neighborhood = input("Enter neighborhood (von_neumann/moore) [default von_neumann]: ").strip().lower()
    if neighborhood not in ("von_neumann", "moore"):
        neighborhood = "von_neumann"
    iterations = get_input("Enter number of iterations", 30, int)

    bounds = (-10.0, 10.0)
    print(f"Total cells: {rows * cols} ({rows}x{cols} grid, {neighborhood} neighborhood)\n")

    # 3. Initialize Population
    grid = [[[random.uniform(*bounds), random.uniform(*bounds)] for _ in range(cols)] for _ in range(rows)]
    # 4. Evaluate Fitness
    fitness_grid = [[objective_function(grid[r][c]) for c in range(cols)] for r in range(rows)]

    best_pos = grid[0][0][:]
    best_fit = fitness_grid[0][0]

    # 6. Iterate
    with ThreadPoolExecutor() as executor:
        for it in range(1, iterations + 1):
            tasks = [
                (r, c, grid, fitness_grid, rows, cols, neighborhood, bounds)
                for r in range(rows)
                for c in range(cols)
            ]
            # 5. Update States in parallel
            results = list(executor.map(update_cell, tasks))

            idx = 0
            for r in range(rows):
                for c in range(cols):
                    pos, fit = results[idx]
                    grid[r][c] = pos
                    fitness_grid[r][c] = fit
                    if fit < best_fit:
                        best_fit = fit
                        best_pos = pos[:]
                    idx += 1

            if it == 1 or it % 5 == 0 or it == iterations:
                print(
                    f"Iteration {it:3d} | Best Cell = ({best_pos[0]:.6f}, {best_pos[1]:.6f}) "
                    f"| Best f(x, y) = {best_fit:.6f}"
                )

    # 7. Output the Best Solution
    print("\n--- Best Solution Found ---")
    print(f"Position (x, y) = ({best_pos[0]:.6f}, {best_pos[1]:.6f})")
    print(f"f(x, y) = {best_fit:.6f}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Parallel Cellular Algorithm ===
Minimizing f(x, y) = x^2 + y^2

Enter grid rows [default 4]:
Enter grid columns [default 4]:
Enter neighborhood (von_neumann/moore) [default von_neumann]:
Enter number of iterations [default 30]:
Total cells: 16 (4x4 grid, von_neumann neighborhood)

Iteration   1 | Best Cell = (0.448781, 0.282659) | Best f(x, y) = 0.281301
Iteration   5 | Best Cell = (-0.296691, 0.050117) | Best f(x, y) = 0.090537
Iteration  10 | Best Cell = (-0.004466, 0.014754) | Best f(x, y) = 0.000238
Iteration  15 | Best Cell = (-0.004466, 0.014754) | Best f(x, y) = 0.000238
Iteration  20 | Best Cell = (-0.004466, 0.014754) | Best f(x, y) = 0.000238
Iteration  25 | Best Cell = (0.000350, -0.009912) | Best f(x, y) = 0.000098
Iteration  30 | Best Cell = (0.000350, -0.009912) | Best f(x, y) = 0.000098

--- Best Solution Found ---
Position (x, y) = (0.000350, -0.009912)
f(x, y) = 0.000098
"""
