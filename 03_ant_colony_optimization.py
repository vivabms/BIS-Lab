"""Ant Colony Optimization (ACO) for the Traveling Salesman Problem (TSP).

Finds the shortest route visiting all cities and returning to the origin city.
"""

import math
import random


def get_input(prompt: str, default, cast_type):
    raw = input(f"{prompt} [default {default}]: ").strip()
    return cast_type(raw) if raw else default


def euclidean_distance(c1: tuple[float, float], c2: tuple[float, float]) -> float:
    return math.hypot(c1[0] - c2[0], c1[1] - c2[1])


def get_cities() -> list[tuple[float, float]]:
    default_cities = [(0.0, 0.0), (1.0, 5.0), (5.0, 2.0), (6.0, 6.0), (8.0, 3.0)]
    choice = input("Use default 5 sample cities? (y/n) [default y]: ").strip().lower()
    if choice in ("", "y", "yes"):
        return default_cities

    n = get_input("Enter number of cities", 5, int)
    cities = []
    for i in range(n):
        raw = input(f"Enter x y coordinates for City {i} (space-separated): ").strip()
        x_str, y_str = raw.split()
        cities.append((float(x_str), float(y_str)))
    return cities


def tour_length(tour: list[int], dist_matrix: list[list[float]]) -> float:
    total = 0.0
    for i in range(len(tour)):
        total += dist_matrix[tour[i]][tour[(i + 1) % len(tour)]]
    return total


def main():
    print("=== Ant Colony Optimization (ACO) for TSP ===\n")

    # 1. Define the Problem
    cities = get_cities()
    num_cities = len(cities)
    dist_matrix = [
        [euclidean_distance(cities[i], cities[j]) for j in range(num_cities)]
        for i in range(num_cities)
    ]

    # 2. Initialize Parameters
    num_ants = get_input("Enter number of ants", 10, int)
    alpha = get_input("Enter pheromone importance (alpha)", 1.0, float)
    beta = get_input("Enter heuristic importance (beta)", 2.0, float)
    rho = get_input("Enter evaporation rate (rho, 0-1)", 0.5, float)
    init_pheromone = get_input("Enter initial pheromone value", 1.0, float)
    iterations = get_input("Enter number of iterations", 30, int)

    pheromones = [[init_pheromone for _ in range(num_cities)] for _ in range(num_cities)]
    best_tour = None
    best_length = float("inf")

    # 5. Iterate
    for it in range(1, iterations + 1):
        all_tours = []
        all_lengths = []

        # 3. Construct Solutions
        for _ in range(num_ants):
            start = random.randrange(num_cities)
            tour = [start]
            unvisited = set(range(num_cities)) - {start}

            while unvisited:
                curr = tour[-1]
                weights = []
                candidates = list(unvisited)
                for nxt in candidates:
                    dist = dist_matrix[curr][nxt]
                    eta = 1.0 / dist if dist > 0 else 1e6
                    tau = pheromones[curr][nxt]
                    weights.append((tau ** alpha) * (eta ** beta))

                total_weight = sum(weights)
                if total_weight == 0:
                    next_city = random.choice(candidates)
                else:
                    next_city = random.choices(candidates, weights=weights, k=1)[0]

                tour.append(next_city)
                unvisited.remove(next_city)

            length = tour_length(tour, dist_matrix)
            all_tours.append(tour)
            all_lengths.append(length)

            if length < best_length:
                best_length = length
                best_tour = tour[:]

        # 4. Update Pheromones
        for i in range(num_cities):
            for j in range(num_cities):
                pheromones[i][j] *= (1.0 - rho)

        for tour, length in zip(all_tours, all_lengths):
            deposit = 1.0 / length if length > 0 else 1.0
            for i in range(num_cities):
                a, b = tour[i], tour[(i + 1) % num_cities]
                pheromones[a][b] += deposit
                pheromones[b][a] += deposit

        if it == 1 or it % 5 == 0 or it == iterations:
            print(f"Iteration {it:3d} | Best Route = {best_tour + [best_tour[0]]} | Best Distance = {best_length:.4f}")

    # 6. Output the Best Solution
    print("\n--- Best Solution Found ---")
    print(f"Cities: {cities}")
    print(f"Optimal Route: {best_tour + [best_tour[0]]}")
    print(f"Shortest Distance: {best_length:.4f}")


if __name__ == "__main__":
    main()


"""
Sample Output (using default inputs):
=== Ant Colony Optimization (ACO) for TSP ===

Use default 5 sample cities? (y/n) [default y]:
Enter number of ants [default 10]:
Enter pheromone importance (alpha) [default 1.0]:
Enter heuristic importance (beta) [default 2.0]:
Enter evaporation rate (rho, 0-1) [default 0.5]:
Enter initial pheromone value [default 1.0]:
Enter number of iterations [default 30]:
Iteration   1 | Best Route = [4, 2, 0, 1, 3, 4] | Best Distance = 22.3510
Iteration   5 | Best Route = [0, 1, 3, 4, 2, 0] | Best Distance = 22.3510
Iteration  10 | Best Route = [0, 1, 3, 4, 2, 0] | Best Distance = 22.3510
Iteration  15 | Best Route = [0, 1, 3, 4, 2, 0] | Best Distance = 22.3510
Iteration  20 | Best Route = [0, 1, 3, 4, 2, 0] | Best Distance = 22.3510
Iteration  25 | Best Route = [0, 1, 3, 4, 2, 0] | Best Distance = 22.3510
Iteration  30 | Best Route = [0, 1, 3, 4, 2, 0] | Best Distance = 22.3510

--- Best Solution Found ---
Cities: [(0.0, 0.0), (1.0, 5.0), (5.0, 2.0), (6.0, 6.0), (8.0, 3.0)]
Optimal Route: [0, 1, 3, 4, 2, 0]
Shortest Distance: 22.3510
"""
