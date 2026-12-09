import random
import math
from concurrent.futures import ThreadPoolExecutor

def pca_wsn_topology():
    num_sensors = int(input("Enter number of sensor nodes (e.g., 30): "))
    rows = int(input("Enter cellular grid rows (e.g., 4): "))
    cols = int(input("Enter cellular grid cols (e.g., 4): "))
    iterations = int(input("Enter iterations (e.g., 60): "))

    random.seed(7)
    sensors = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(num_sensors)]
    sinks = [(25.0, 50.0), (75.0, 50.0)]
    comm_range = 45.0

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def evaluate(ch_mask):
        chs = [i for i, bit in enumerate(ch_mask) if bit == 1]
        if not chs:
            return 1e9

        energy_cost = 0.0
        penalty = 0.0

        for s_idx in range(num_sensors):
            if s_idx in chs:
                continue
            d_min = min(dist(sensors[s_idx], sensors[c]) for c in chs)
            if d_min > comm_range:
                penalty += 500.0 * (d_min - comm_range)
            energy_cost += d_min ** 2

        for c in chs:
            d_sink = min(dist(sensors[c], sk) for sk in sinks)
            hops = math.ceil(d_sink / comm_range)
            if hops > 3:
                penalty += 1000.0 * (hops - 3)
            energy_cost += 2.5 * (d_sink ** 2)

        return energy_cost + penalty

    grid = [[[1 if random.random() < 0.25 else 0 for _ in range(num_sensors)] for _ in range(cols)] for _ in range(rows)]

    def update_cell(rc):
        r, c = rc
        nbrs = [grid[(r + dr) % rows][(c + dc) % cols] for dr in (-1, 0, 1) for dc in (-1, 0, 1)]
        best_nbr = min(nbrs, key=evaluate)
        cand = [best_nbr[i] if random.random() < 0.5 else grid[r][c][i] for i in range(num_sensors)]
        idx = random.randint(0, num_sensors - 1)
        cand[idx] ^= 1
        return cand if evaluate(cand) < evaluate(grid[r][c]) else grid[r][c]

    with ThreadPoolExecutor() as ex:
        for _ in range(iterations):
            coords = [(r, c) for r in range(rows) for c in range(cols)]
            updated = list(ex.map(update_cell, coords))
            for (r, c), val in zip(coords, updated):
                grid[r][c] = val

    best_mask = min((cell for row in grid for cell in row), key=evaluate)
    ch_indices = [i for i, b in enumerate(best_mask) if b == 1]
    print(f"\nMinimum Transmission Energy Metric: {evaluate(best_mask):.2f}")
    print(f"Selected Cluster Heads ({len(ch_indices)} nodes): {ch_indices}")

if __name__ == "__main__":
    pca_wsn_topology()