import random
from concurrent.futures import ThreadPoolExecutor

def objective_func(pos):
    # Minimize f(x, y) = (x - 3)^2 + (y + 2)^2
    return (pos[0] - 3)**2 + (pos[1] + 2)**2

def parallel_cellular_algorithm():
    # Take user inputs
    rows = int(input("Enter number of grid rows (e.g., 5): "))
    cols = int(input("Enter number of grid columns (e.g., 5): "))
    iterations = int(input("Enter number of iterations (e.g., 50): "))
    low = float(input("Enter lower bound (e.g., -10): "))
    high = float(input("Enter upper bound (e.g., 10): "))
    dim = 2

    grid = [[[random.uniform(low, high) for _ in range(dim)] for _ in range(cols)] for _ in range(rows)]

    def get_neighbors(r, c):
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                nr, nc = (r + dr) % rows, (c + dc) % cols
                neighbors.append(grid[nr][nc])
        return neighbors

    def update_cell(coords):
        r, c = coords
        neighbors = get_neighbors(r, c)
        best_neighbor = min(neighbors, key=objective_func)
        new_state = [
            grid[r][c][d] + 0.5 * (best_neighbor[d] - grid[r][c][d]) + random.gauss(0, 0.1)
            for d in range(dim)
        ]
        return new_state if objective_func(new_state) < objective_func(grid[r][c]) else grid[r][c]

    with ThreadPoolExecutor() as executor:
        for _ in range(iterations):
            coords = [(r, c) for r in range(rows) for c in range(cols)]
            updated_flat = list(executor.map(update_cell, coords))
            for idx, (r, c) in enumerate(coords):
                grid[r][c] = updated_flat[idx]

    all_cells = [cell for row in grid for cell in row]
    best_cell = min(all_cells, key=objective_func)
    print(f"\nBest Cell: {[round(x, 4) for x in best_cell]}, Min Fitness: {objective_func(best_cell):.6f}")

if __name__ == "__main__":
    parallel_cellular_algorithm()