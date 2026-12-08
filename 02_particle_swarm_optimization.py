"""Particle Swarm Optimization (PSO) for Mobile Network Tower Placement.

Finds the optimal 2D location for a mobile network tower to maximize
population coverage across an area.
"""

import math
import random


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def build_demand_zones(width: float, length: float) -> list[tuple[float, float]]:
    """Create 20 demand zones: 19 clustered around the urban hub and 1 remote outlier."""
    hub_x, hub_y = 0.52 * width, 0.48 * length
    zones = [(hub_x, hub_y)]
    for i in range(18):
        angle = (2 * math.pi * i) / 18.0
        radius = 0.12 * min(width, length) * (1 + (i % 3))
        zones.append((hub_x + radius * math.cos(angle), hub_y + radius * math.sin(angle)))
    zones.append((0.02 * width, 0.02 * length))
    return zones


def evaluate_tower(pos: list[float], zones: list[tuple[float, float]], radius: float) -> tuple[float, float]:
    """Return (fitness_score, coverage_percentage) for a candidate tower location."""
    covered = 0
    signal_sum = 0.0
    for zx, zy in zones:
        dist = math.hypot(pos[0] - zx, pos[1] - zy)
        if dist <= radius:
            covered += 1
        signal_sum += max(0.0, 1.0 - dist / (2.0 * radius))

    coverage_pct = (covered / len(zones)) * 100.0
    fitness = coverage_pct + 0.01 * (signal_sum / len(zones))
    return fitness, coverage_pct


def main():
    print("=== Particle Swarm Optimization: Mobile Tower Placement ===\n")

    # Input area dimensions, particles, and iterations
    width = max(1.0, get_input("Enter area width (km)", 10.0, float))
    length = max(1.0, get_input("Enter area length (km)", 10.0, float))
    num_particles = max(2, get_input("Enter number of particles", 20, int))
    iterations = max(1, get_input("Enter iterations", 100, int))

    w, c1, c2 = 0.5, 1.5, 1.5
    coverage_radius = 0.48 * min(width, length)
    zones = build_demand_zones(width, length)

    # Initialize positions and velocities
    positions = [[random.uniform(0.0, width), random.uniform(0.0, length)] for _ in range(num_particles)]
    velocities = [[random.uniform(-1.0, 1.0), random.uniform(-1.0, 1.0)] for _ in range(num_particles)]

    pbest_pos = [p[:] for p in positions]
    pbest_fit = [evaluate_tower(p, zones, coverage_radius)[0] for p in positions]

    best_idx = max(range(num_particles), key=lambda i: pbest_fit[i])
    gbest_pos = pbest_pos[best_idx][:]
    gbest_fit = pbest_fit[best_idx]
    _, gbest_cov = evaluate_tower(gbest_pos, zones, coverage_radius)

    # Optimize tower position
    for it in range(1, iterations + 1):
        for i in range(num_particles):
            for d, limit in enumerate((width, length)):
                r1, r2 = random.random(), random.random()
                velocities[i][d] = (
                    w * velocities[i][d]
                    + c1 * r1 * (pbest_pos[i][d] - positions[i][d])
                    + c2 * r2 * (gbest_pos[d] - positions[i][d])
                )
                positions[i][d] = max(0.0, min(limit, positions[i][d] + velocities[i][d]))

            fit, cov = evaluate_tower(positions[i], zones, coverage_radius)
            if fit > pbest_fit[i]:
                pbest_fit[i] = fit
                pbest_pos[i] = positions[i][:]
                if fit > gbest_fit:
                    gbest_fit = fit
                    gbest_pos = positions[i][:]
                    gbest_cov = cov

        if it == 1 or it % 20 == 0 or it == iterations:
            print(
                f"Iteration {it:3d} | Best Location = ({gbest_pos[0]:.2f}, {gbest_pos[1]:.2f}) "
                f"| Coverage = {gbest_cov:.0f}%"
            )

    print(f"\nBest tower location: ({gbest_pos[0]:.1f}, {gbest_pos[1]:.1f})")
    print(f"Maximum coverage: {gbest_cov:.0f}%")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Particle Swarm Optimization: Mobile Tower Placement ===

Enter area width (km) [default 10.0]:
Enter area length (km) [default 10.0]:
Enter number of particles [default 20]:
Enter iterations [default 100]:
Iteration   1 | Best Location = (5.19, 4.73) | Coverage = 95%
Iteration  20 | Best Location = (5.20, 4.80) | Coverage = 95%
Iteration  40 | Best Location = (5.20, 4.80) | Coverage = 95%
Iteration  60 | Best Location = (5.20, 4.80) | Coverage = 95%
Iteration  80 | Best Location = (5.20, 4.80) | Coverage = 95%
Iteration 100 | Best Location = (5.20, 4.80) | Coverage = 95%

Best tower location: (5.2, 4.8)
Maximum coverage: 95%
"""
