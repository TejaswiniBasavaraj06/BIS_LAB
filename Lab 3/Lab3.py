import random
import math

def dist(c1, c2):
    return math.hypot(c1[0] - c2[0], c1[1] - c2[1])

def aco_tsp():
    # Take user inputs
    num_cities = int(input("Enter number of cities (e.g., 5): "))
    cities = []
    for i in range(num_cities):
        x, y = map(float, input(f"Enter x y coordinates for city {i + 1}: ").split())
        cities.append((x, y))

    num_ants = int(input("Enter number of ants (e.g., 10): "))
    iterations = int(input("Enter number of iterations (e.g., 50): "))
    alpha = float(input("Enter pheromone importance alpha (e.g., 1.0): "))
    beta = float(input("Enter heuristic importance beta (e.g., 2.0): "))
    rho = float(input("Enter evaporation rate rho (0.0 to 1.0, e.g., 0.5): "))
    init_pheromone = float(input("Enter initial pheromone value (e.g., 1.0): "))
    Q = 100.0

    dist_matrix = [[dist(cities[i], cities[j]) for j in range(num_cities)] for i in range(num_cities)]
    pheromone = [[init_pheromone for _ in range(num_cities)] for _ in range(num_cities)]

    best_tour = None
    best_length = float('inf')

    for _ in range(iterations):
        all_tours = []
        for _ in range(num_ants):
            start = random.randint(0, num_cities - 1)
            tour = [start]
            unvisited = set(range(num_cities)) - {start}

            while unvisited:
                curr = tour[-1]
                probs = []
                for nxt in unvisited:
                    tau = pheromone[curr][nxt] ** alpha
                    eta = (1.0 / (dist_matrix[curr][nxt] + 1e-10)) ** beta
                    probs.append((nxt, tau * eta))

                total = sum(p for _, p in probs)
                r = random.uniform(0, total)
                cum = 0
                for nxt, p in probs:
                    cum += p
                    if r <= cum:
                        tour.append(nxt)
                        unvisited.remove(nxt)
                        break

            length = sum(dist_matrix[tour[i]][tour[(i + 1) % num_cities]] for i in range(num_cities))
            all_tours.append((tour, length))

            if length < best_length:
                best_length = length
                best_tour = tour

        for i in range(num_cities):
            for j in range(num_cities):
                pheromone[i][j] *= (1 - rho)

        for tour, length in all_tours:
            deposit = Q / (length + 1e-10)
            for i in range(num_cities):
                u, v = tour[i], tour[(i + 1) % num_cities]
                pheromone[u][v] += deposit
                pheromone[v][u] += deposit

    print(f"\nBest Tour (0-indexed): {best_tour}, Shortest Distance: {best_length:.4f}")

if __name__ == "__main__":
    aco_tsp()