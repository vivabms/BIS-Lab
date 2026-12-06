"""Particle Swarm Optimization (PSO) for Function Optimization.

Finds the minimum of f(x, y) = x^2 + y^2.
"""

import random


# 1. Define the Problem
def objective_function(position: list[float]) -> float:
    """Sphere function to minimize: f(x, y) = x^2 + y^2 (min at (0, 0) -> 0)."""
    return sum(coord ** 2 for coord in position)


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def main():
    print("=== Particle Swarm Optimization (PSO) ===")
    print("Minimizing f(x, y) = x^2 + y^2\n")

    # 2. Initialize Parameters
    num_particles = get_input("Enter number of particles", 20, int)
    w = get_input("Enter inertia weight (w)", 0.5, float)
    c1 = get_input("Enter cognitive coefficient (c1)", 1.5, float)
    c2 = get_input("Enter social coefficient (c2)", 1.5, float)
    iterations = get_input("Enter number of iterations", 50, int)

    bounds = (-10.0, 10.0)
    dims = 2

    # 3. Initialize Particles
    positions = [[random.uniform(*bounds) for _ in range(dims)] for _ in range(num_particles)]
    velocities = [[random.uniform(-1.0, 1.0) for _ in range(dims)] for _ in range(num_particles)]

    pbest_pos = [pos[:] for pos in positions]
    # 4. Evaluate Fitness
    pbest_val = [objective_function(pos) for pos in positions]

    best_idx = min(range(num_particles), key=lambda i: pbest_val[i])
    gbest_pos = pbest_pos[best_idx][:]
    gbest_val = pbest_val[best_idx]

    # 6. Iterate
    for it in range(1, iterations + 1):
        for i in range(num_particles):
            # 5. Update Velocities and Positions
            for d in range(dims):
                r1, r2 = random.random(), random.random()
                velocities[i][d] = (
                    w * velocities[i][d]
                    + c1 * r1 * (pbest_pos[i][d] - positions[i][d])
                    + c2 * r2 * (gbest_pos[d] - positions[i][d])
                )
                positions[i][d] += velocities[i][d]
                positions[i][d] = max(bounds[0], min(bounds[1], positions[i][d]))

            val = objective_function(positions[i])
            if val < pbest_val[i]:
                pbest_val[i] = val
                pbest_pos[i] = positions[i][:]
                if val < gbest_val:
                    gbest_val = val
                    gbest_pos = positions[i][:]

        if it == 1 or it % 10 == 0 or it == iterations:
            print(
                f"Iteration {it:3d} | Best Position = ({gbest_pos[0]:.6f}, {gbest_pos[1]:.6f}) "
                f"| Best f(x, y) = {gbest_val:.6f}"
            )

    # 7. Output the Best Solution
    print("\n--- Best Solution Found ---")
    print(f"Position (x, y) = ({gbest_pos[0]:.6f}, {gbest_pos[1]:.6f})")
    print(f"f(x, y) = {gbest_val:.6f}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Particle Swarm Optimization (PSO) ===
Minimizing f(x, y) = x^2 + y^2

Enter number of particles [default 20]:
Enter inertia weight (w) [default 0.5]:
Enter cognitive coefficient (c1) [default 1.5]:
Enter social coefficient (c2) [default 1.5]:
Enter number of iterations [default 50]:
Iteration   1 | Best Position = (0.604301, -1.287202) | Best f(x, y) = 2.022069
Iteration  10 | Best Position = (-0.026599, -0.017229) | Best f(x, y) = 0.001004
Iteration  20 | Best Position = (-0.000840, 0.002346) | Best f(x, y) = 0.000006
Iteration  30 | Best Position = (0.000014, 0.000034) | Best f(x, y) = 0.000000
Iteration  40 | Best Position = (0.000014, 0.000009) | Best f(x, y) = 0.000000
Iteration  50 | Best Position = (-0.000001, 0.000002) | Best f(x, y) = 0.000000

--- Best Solution Found ---
Position (x, y) = (-0.000001, 0.000002)
f(x, y) = 0.000000
"""
