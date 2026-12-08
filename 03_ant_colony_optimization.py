"""Ant Colony Optimization (ACO) for Delivery Vehicle Routing (TSP).

Finds the shortest closed route for a delivery vehicle visiting all cities
and returning to the starting city.
"""

import math
import random

DEFAULT_COORDS = [(0.0, 0.0), (0.0, 3.0), (4.0, 3.0), (4.0, 0.0)]


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def city_label(index: int) -> str:
    return chr(ord("A") + index) if index < 26 else f"C{index + 1}"


def euclidean_distance(c1: tuple[float, float], c2: tuple[float, float]) -> float:
    return math.hypot(c1[0] - c2[0], c1[1] - c2[1])


def get_cities() -> list[tuple[float, float]]:
    num_cities = max(3, get_input("Enter number of cities", 4, int))
    print("Enter coordinates (x y):")
    cities = []
    for i in range(num_cities):
        label = city_label(i)
        if num_cities == 4 and i < len(DEFAULT_COORDS):
            dx, dy = DEFAULT_COORDS[i]
            raw = input(f"{label} [default {int(dx)} {int(dy)}]: ").strip()
            x_str, y_str = raw.split() if raw else (str(dx), str(dy))
        else:
            raw = input(f"{label}: ").strip()
            x_str, y_str = raw.split()
        cities.append((float(x_str), float(y_str)))
    return cities


def route_distance(route: list[int], dist_matrix: list[list[float]]) -> float:
    return sum(dist_matrix[route[i]][route[(i + 1) % len(route)]] for i in range(len(route)))


def format_route(route: list[int]) -> str:
    start_pos = route.index(0)
    rotated = route[start_pos:] + route[:start_pos]
    if len(rotated) > 2 and rotated[-1] < rotated[1]:
        rotated = [rotated[0]] + list(reversed(rotated[1:]))
    return " -> ".join(city_label(c) for c in rotated + [rotated[0]])


def format_distance(dist: float) -> str:
    return f"{int(round(dist))} km" if math.isclose(dist, round(dist), abs_tol=1e-6) else f"{dist:.2f} km"


def main():
    print("=== Ant Colony Optimization: Delivery Route (TSP) ===\n")

    # Input cities, coordinates, ants, and iterations
    cities = get_cities()
    num_cities = len(cities)
    dist_matrix = [
        [euclidean_distance(cities[i], cities[j]) for j in range(num_cities)]
        for i in range(num_cities)
    ]

    num_ants = max(1, get_input("Enter number of ants", 20, int))
    iterations = max(1, get_input("Enter iterations", 100, int))

    alpha, beta, rho = 1.0, 2.0, 0.5
    pheromones = [[1.0 for _ in range(num_cities)] for _ in range(num_cities)]
    best_route = None
    best_distance = float("inf")

    # Run ACO iterations
    for it in range(1, iterations + 1):
        all_routes = []
        all_distances = []

        for _ in range(num_ants):
            start = random.randrange(num_cities)
            route = [start]
            unvisited = set(range(num_cities)) - {start}

            while unvisited:
                curr = route[-1]
                candidates = list(unvisited)
                weights = []
                for nxt in candidates:
                    dist = dist_matrix[curr][nxt]
                    eta = 1.0 / dist if dist > 0 else 1e6
                    weights.append((pheromones[curr][nxt] ** alpha) * (eta ** beta))

                next_city = (
                    random.choices(candidates, weights=weights, k=1)[0]
                    if sum(weights) > 0
                    else random.choice(candidates)
                )
                route.append(next_city)
                unvisited.remove(next_city)

            dist = route_distance(route, dist_matrix)
            all_routes.append(route)
            all_distances.append(dist)

            if dist < best_distance:
                best_distance = dist
                best_route = route[:]

        # Evaporate and deposit pheromones
        for i in range(num_cities):
            for j in range(num_cities):
                pheromones[i][j] *= (1.0 - rho)

        for route, dist in zip(all_routes, all_distances):
            deposit = 1.0 / dist if dist > 0 else 1.0
            for i in range(num_cities):
                a, b = route[i], route[(i + 1) % num_cities]
                pheromones[a][b] += deposit
                pheromones[b][a] += deposit

        if it == 1 or it % 20 == 0 or it == iterations:
            print(f"Iteration {it:3d} | Best Route = {format_route(best_route)} | Distance = {format_distance(best_distance)}")

    print(f"\nBest route: {format_route(best_route)}")
    print(f"Minimum distance: {format_distance(best_distance)}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Ant Colony Optimization: Delivery Route (TSP) ===

Enter number of cities [default 4]:
Enter coordinates (x y):
A [default 0 0]:
B [default 0 3]:
C [default 4 3]:
D [default 4 0]:
Enter number of ants [default 20]:
Enter iterations [default 100]:
Iteration   1 | Best Route = A -> B -> C -> D -> A | Distance = 14 km
Iteration  20 | Best Route = A -> B -> C -> D -> A | Distance = 14 km
Iteration  40 | Best Route = A -> B -> C -> D -> A | Distance = 14 km
Iteration  60 | Best Route = A -> B -> C -> D -> A | Distance = 14 km
Iteration  80 | Best Route = A -> B -> C -> D -> A | Distance = 14 km
Iteration 100 | Best Route = A -> B -> C -> D -> A | Distance = 14 km

Best route: A -> B -> C -> D -> A
Minimum distance: 14 km
"""
