"""Grey Wolf Optimizer (GWO) for Delivery Route Optimization.

Uses alpha, beta, and delta leadership hierarchy with random-key route
decoding to find the shortest closed delivery route across cities.
"""

import math
import random

DEFAULT_CITIES = ["A", "B", "C", "D"]
DEFAULT_DIST_MATRIX = [
    [0, 10, 5, 7],
    [10, 0, 6, 7],
    [5, 6, 0, 12],
    [7, 7, 12, 0],
]


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def build_distance_matrix(num_cities: int) -> list[list[float]]:
    if num_cities == 4:
        return [row[:] for row in DEFAULT_DIST_MATRIX]

    matrix = [[0.0] * num_cities for _ in range(num_cities)]
    for i in range(num_cities):
        for j in range(i + 1, num_cities):
            dist = 5 + ((i * 7 + j * 11) % 15)
            matrix[i][j] = dist
            matrix[j][i] = dist
    return matrix


def decode_route(position: list[float]) -> list[int]:
    """Decode continuous wolf position into a valid city permutation."""
    return sorted(range(len(position)), key=lambda idx: position[idx])


def route_distance(route: list[int], dist_matrix: list[list[float]]) -> float:
    return sum(dist_matrix[route[i]][route[(i + 1) % len(route)]] for i in range(len(route)))


def format_route(route: list[int], city_names: list[str]) -> str:
    start_pos = route.index(0)
    rotated = route[start_pos:] + route[:start_pos]
    if len(rotated) > 2 and rotated[-1] < rotated[1]:
        rotated = [rotated[0]] + list(reversed(rotated[1:]))
    return " -> ".join(city_names[c] for c in rotated + [rotated[0]])


def format_distance(dist: float) -> str:
    return f"{int(round(dist))} km" if math.isclose(dist, round(dist), abs_tol=1e-6) else f"{dist:.2f} km"


def main():
    print("=== Grey Wolf Optimizer: Delivery Route Optimization ===\n")

    # Input cities, wolves, and iterations
    num_cities = max(3, get_input("Enter number of cities", 4, int))
    default_names = " ".join(
        DEFAULT_CITIES[:num_cities]
        if num_cities <= len(DEFAULT_CITIES)
        else [chr(ord("A") + i) if i < 26 else f"C{i + 1}" for i in range(num_cities)]
    )
    raw_cities = input(f"Enter cities [default {default_names}]: ").strip()
    city_names = raw_cities.split() if raw_cities else default_names.split()
    if len(city_names) != num_cities:
        city_names = default_names.split()

    num_wolves = max(3, get_input("Enter number of wolves", 20, int))
    iterations = max(1, get_input("Enter iterations", 100, int))

    dist_matrix = build_distance_matrix(num_cities)
    bounds = (0.0, 10.0)

    # Initialize random route encodings
    wolves = [[random.uniform(*bounds) for _ in range(num_cities)] for _ in range(num_wolves)]

    alpha_pos = [0.0] * num_cities
    beta_pos = [0.0] * num_cities
    delta_pos = [0.0] * num_cities
    alpha_score = beta_score = delta_score = float("inf")
    best_route = list(range(num_cities))

    # Run GWO iterations
    for it in range(1, iterations + 1):
        for wolf in wolves:
            route = decode_route(wolf)
            dist = route_distance(route, dist_matrix)

            if dist < alpha_score:
                delta_score, delta_pos = beta_score, beta_pos[:]
                beta_score, beta_pos = alpha_score, alpha_pos[:]
                alpha_score, alpha_pos = dist, wolf[:]
                best_route = route[:]
            elif dist < beta_score:
                delta_score, delta_pos = beta_score, beta_pos[:]
                beta_score, beta_pos = dist, wolf[:]
            elif dist < delta_score:
                delta_score, delta_pos = dist, wolf[:]

        a = 2.0 - 2.0 * (it / iterations)

        # Update wolf positions using Alpha, Beta, and Delta leaders
        for i in range(num_wolves):
            for d in range(num_cities):
                r1, r2 = random.random(), random.random()
                X1 = alpha_pos[d] - (2 * a * r1 - a) * abs(2 * r2 * alpha_pos[d] - wolves[i][d])

                r1, r2 = random.random(), random.random()
                X2 = beta_pos[d] - (2 * a * r1 - a) * abs(2 * r2 * beta_pos[d] - wolves[i][d])

                r1, r2 = random.random(), random.random()
                X3 = delta_pos[d] - (2 * a * r1 - a) * abs(2 * r2 * delta_pos[d] - wolves[i][d])

                wolves[i][d] = max(bounds[0], min(bounds[1], (X1 + X2 + X3) / 3.0))

        if it == 1 or it % 20 == 0 or it == iterations:
            print(
                f"Iteration {it:3d} | Best Route = {format_route(best_route, city_names)} "
                f"| Distance = {format_distance(alpha_score)}"
            )

    print(f"\nOptimal route: {format_route(best_route, city_names)}")
    print(f"Minimum distance: {format_distance(alpha_score)}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Grey Wolf Optimizer: Delivery Route Optimization ===

Enter number of cities [default 4]:
Enter cities [default A B C D]:
Enter number of wolves [default 20]:
Enter iterations [default 100]:
Iteration   1 | Best Route = A -> C -> B -> D -> A | Distance = 25 km
Iteration  20 | Best Route = A -> C -> B -> D -> A | Distance = 25 km
Iteration  40 | Best Route = A -> C -> B -> D -> A | Distance = 25 km
Iteration  60 | Best Route = A -> C -> B -> D -> A | Distance = 25 km
Iteration  80 | Best Route = A -> C -> B -> D -> A | Distance = 25 km
Iteration 100 | Best Route = A -> C -> B -> D -> A | Distance = 25 km

Optimal route: A -> C -> B -> D -> A
Minimum distance: 25 km
"""
