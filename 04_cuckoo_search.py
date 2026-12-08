"""Cuckoo Search (CS) for Optimal Delivery Warehouse Placement.

Uses Lévy flights and nest abandonment to find the warehouse coordinates (x, y)
that minimize total daily delivery distance to customer demand zones.
"""

import math
import random


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def build_customer_zones(width: float, length: float) -> list[tuple[float, float, int]]:
    """Return customer zones as (x, y, daily_orders) scaled to the city area."""
    normalized_zones = [
        (0.20, 0.30, 15),
        (0.40, 0.70, 20),
        (0.60, 0.50, 30),
        (0.80, 0.30, 15),
        (0.55, 0.25, 20),
    ]
    return [(nx * width, ny * length, orders) for nx, ny, orders in normalized_zones]


def delivery_distance(pos: list[float], zones: list[tuple[float, float, int]]) -> float:
    """Compute weighted average delivery distance (km) per order."""
    total_orders = sum(orders for _, _, orders in zones)
    weighted_dist = sum(
        orders * math.hypot(pos[0] - zx, pos[1] - zy)
        for zx, zy, orders in zones
    )
    return weighted_dist / total_orders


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
        steps.append(u / (abs(v) ** (1 / beta)))
    return steps


def main():
    print("=== Cuckoo Search: Delivery Warehouse Placement ===\n")

    # Input city dimensions, nests, discovery rate, and iterations
    width = max(1.0, get_input("Enter city area width (km)", 10.0, float))
    length = max(1.0, get_input("Enter city area length (km)", 10.0, float))
    num_nests = max(2, get_input("Enter number of nests", 20, int))
    pa = get_input("Enter discovery probability (pa, 0-1)", 0.25, float)
    iterations = max(1, get_input("Enter iterations", 100, int))

    zones = build_customer_zones(width, length)
    limits = (width, length)

    # Initialize random nest locations
    nests = [[random.uniform(0.0, width), random.uniform(0.0, length)] for _ in range(num_nests)]
    distances = [delivery_distance(nest, zones) for nest in nests]

    best_idx = min(range(num_nests), key=lambda i: distances[i])
    best_nest = nests[best_idx][:]
    best_dist = distances[best_idx]

    # Optimize warehouse location via Lévy flights
    for it in range(1, iterations + 1):
        for i in range(num_nests):
            step = levy_flight(2)
            candidate = [
                max(0.0, min(limits[d], nests[i][d] + 0.1 * step[d] * (nests[i][d] - best_nest[d])))
                for d in range(2)
            ]
            cand_dist = delivery_distance(candidate, zones)
            j = random.randrange(num_nests)
            if cand_dist < distances[j]:
                nests[j] = candidate
                distances[j] = cand_dist

        # Abandon worst nests and build new ones
        num_abandon = max(1, int(pa * num_nests))
        worst_indices = sorted(range(num_nests), key=lambda i: distances[i], reverse=True)[:num_abandon]
        for idx in worst_indices:
            nests[idx] = [random.uniform(0.0, width), random.uniform(0.0, length)]
            distances[idx] = delivery_distance(nests[idx], zones)

        curr_best_idx = min(range(num_nests), key=lambda i: distances[i])
        if distances[curr_best_idx] < best_dist:
            best_dist = distances[curr_best_idx]
            best_nest = nests[curr_best_idx][:]

        if it == 1 or it % 20 == 0 or it == iterations:
            print(
                f"Iteration {it:3d} | Best Location = ({best_nest[0]:.2f}, {best_nest[1]:.2f}) "
                f"| Avg Delivery Distance = {best_dist:.2f} km"
            )

    print(f"\nBest warehouse location: ({best_nest[0]:.1f}, {best_nest[1]:.1f})")
    print(f"Minimum average delivery distance: {best_dist:.2f} km")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Cuckoo Search: Delivery Warehouse Placement ===

Enter city area width (km) [default 10.0]:
Enter city area length (km) [default 10.0]:
Enter number of nests [default 20]:
Enter discovery probability (pa, 0-1) [default 0.25]:
Enter iterations [default 100]:
Iteration   1 | Best Location = (5.19, 4.83) | Avg Delivery Distance = 2.27 km
Iteration  20 | Best Location = (5.19, 4.83) | Avg Delivery Distance = 2.27 km
Iteration  40 | Best Location = (5.19, 4.83) | Avg Delivery Distance = 2.27 km
Iteration  60 | Best Location = (6.01, 4.99) | Avg Delivery Distance = 2.18 km
Iteration  80 | Best Location = (6.01, 4.99) | Avg Delivery Distance = 2.18 km
Iteration 100 | Best Location = (6.01, 4.99) | Avg Delivery Distance = 2.18 km

Best warehouse location: (6.0, 5.0)
Minimum average delivery distance: 2.18 km
"""
