import random
import math

def aco_vrptw():
    num_customers = int(input("Enter number of customer locations (e.g., 15): "))
    max_cap = float(input("Enter vehicle capacity in kg (e.g., 500): "))
    num_ants = int(input("Enter number of ants (e.g., 20): "))
    iterations = int(input("Enter number of iterations (e.g., 60): "))

    random.seed(10)
    # Node 0 = Depot: (x, y, demand_kg, ready_min, due_min)
    nodes = [(50.0, 50.0, 0, 0, 480)]
    for _ in range(num_customers):
        x, y = random.uniform(10, 90), random.uniform(10, 90)
        demand = random.randint(40, 110)
        ready = random.randint(0, 180)
        due = ready + random.randint(120, 240)
        nodes.append((x, y, demand, ready, due))

    n = len(nodes)
    dist = [[math.hypot(nodes[i][0] - nodes[j][0], nodes[i][1] - nodes[j][1]) for j in range(n)] for i in range(n)]
    pheromone = [[1.0] * n for _ in range(n)]

    best_routes, best_dist = None, float('inf')

    for _ in range(iterations):
        ant_solutions = []
        for _ in range(num_ants):
            unvisited = set(range(1, n))
            routes, total_dist = [], 0.0

            while unvisited:
                curr, load, curr_time = 0, 0, 0.0
                route = [0]
                while True:
                    feasible = []
                    for j in unvisited:
                        _, _, dem, _, d_time = nodes[j]
                        arrival = curr_time + dist[curr][j]
                        if load + dem <= max_cap and arrival <= d_time:
                            feasible.append(j)
                    if not feasible:
                        break

                    weights = [(pheromone[curr][j] ** 1.0) * ((1.0 / (dist[curr][j] + 1e-5)) ** 2.0) for j in feasible]
                    nxt = random.choices(feasible, weights=weights, k=1)[0]
                    curr_time = max(curr_time + dist[curr][nxt], nodes[nxt][3]) + 10.0
                    load += nodes[nxt][2]
                    route.append(nxt)
                    unvisited.remove(nxt)
                    curr = nxt

                route.append(0)
                r_dist = sum(dist[route[k]][route[k + 1]] for k in range(len(route) - 1))
                total_dist += r_dist
                routes.append(route)

            ant_solutions.append((routes, total_dist))
            if total_dist < best_dist:
                best_dist, best_routes = total_dist, routes

        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= 0.6
        for routes, t_dist in ant_solutions:
            dep = 100.0 / t_dist
            for r in routes:
                for k in range(len(r) - 1):
                    pheromone[r[k]][r[k + 1]] += dep

    print(f"\nMinimum Total Distance: {best_dist:.2f} km")
    print(f"Vehicles/Trips Required: {len(best_routes)}")
    for idx, r in enumerate(best_routes, 1):
        print(f"  Route {idx}: {r}")

if __name__ == "__main__":
    aco_vrptw()