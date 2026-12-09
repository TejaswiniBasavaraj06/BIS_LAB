import random
import math

def levy_step(dim, beta=1.5):
    sigma = (math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
             (math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2)))) ** (1 / beta)
    return [random.gauss(0, sigma) / (abs(random.gauss(0, 1)) ** (1 / beta)) for _ in range(dim)]

def cs_2d_dynamic_grid():
    grid_size = int(input("Enter grid size N for N x N grid (e.g., 50): "))
    num_waypoints = int(input("Enter intermediate waypoints (e.g., 5): "))
    n_nests = int(input("Enter number of nests (e.g., 30): "))
    pa = float(input("Enter abandonment probability pa (e.g., 0.25): "))
    iterations = int(input("Enter iterations (e.g., 150): "))

    start = (0.0, 0.0)
    goal = (float(grid_size - 1), float(grid_size - 1))

    random.seed(15)
    # 15 static shelving units (x, y, radius)
    static_obs = [(random.uniform(6, grid_size - 6), random.uniform(6, grid_size - 6), 2.2) for _ in range(15)]

    # 3 moving human workers with linear paths: (start_x, start_y, vx, vy)
    workers = [
        (15.0, 40.0, 0.5, -0.6),
        (35.0, 10.0, -0.4, 0.5),
        (25.0, 25.0, 0.4, 0.4)
    ]

    def evaluate_path(wp_flat):
        pts = [start] + [(wp_flat[i], wp_flat[i + 1]) for i in range(0, len(wp_flat), 2)] + [goal]
        total_len = 0.0
        turn_penalty = 0.0
        collision_penalty = 0.0
        elapsed_time = 0.0

        for k in range(len(pts) - 1):
            dx = pts[k + 1][0] - pts[k][0]
            dy = pts[k + 1][1] - pts[k][1]
            seg_len = math.hypot(dx, dy)
            total_len += seg_len

            # Penalize sharp turns between consecutive segments
            if k > 0:
                prev_dx = pts[k][0] - pts[k - 1][0]
                prev_dy = pts[k][1] - pts[k - 1][1]
                mag1 = math.hypot(prev_dx, prev_dy) + 1e-6
                mag2 = seg_len + 1e-6
                cos_ang = max(-1.0, min(1.0, (prev_dx * dx + prev_dy * dy) / (mag1 * mag2)))
                angle = math.degrees(math.acos(cos_ang))
                if angle > 45.0:
                    turn_penalty += 2.0 * (angle - 45.0)

            # Check static shelving & dynamic moving workers along the segment
            steps = max(1, int(seg_len))
            for s in range(1, steps + 1):
                frac = s / steps
                rx = pts[k][0] + frac * dx
                ry = pts[k][1] + frac * dy
                t = elapsed_time + frac * seg_len

                for ox, oy, rad in static_obs:
                    if math.hypot(rx - ox, ry - oy) < rad:
                        collision_penalty += 500.0

                for wx0, wy0, vx, vy in workers:
                    wx = max(0.0, min(grid_size - 1, wx0 + vx * t))
                    wy = max(0.0, min(grid_size - 1, wy0 + vy * t))
                    if math.hypot(rx - wx, ry - wy) < 2.0:
                        collision_penalty += 800.0

            elapsed_time += seg_len

        return total_len + turn_penalty + collision_penalty

    dim = num_waypoints * 2
    def random_nest():
        nest = []
        for w in range(1, num_waypoints + 1):
            frac = w / (num_waypoints + 1)
            nest.extend([
                max(0.0, min(grid_size - 1, frac * (grid_size - 1) + random.uniform(-12, 12))),
                max(0.0, min(grid_size - 1, frac * (grid_size - 1) + random.uniform(-12, 12)))
            ])
        return nest

    nests = [random_nest() for _ in range(n_nests)]
    fitness = [evaluate_path(n) for n in nests]

    for _ in range(iterations):
        for i in range(n_nests):
            step = levy_step(dim)
            cand = [max(0.0, min(grid_size - 1, nests[i][d] + 1.5 * step[d])) for d in range(dim)]
            f_cand = evaluate_path(cand)
            j = random.randint(0, n_nests - 1)
            if f_cand < fitness[j]:
                nests[j], fitness[j] = cand, f_cand

        paired = sorted(zip(fitness, nests))
        fitness = [f for f, _ in paired]
        nests = [n for _, n in paired]
        for k in range(n_nests - int(pa * n_nests), n_nests):
            nests[k] = random_nest()
            fitness[k] = evaluate_path(nests[k])

    best = nests[0]
    path = [(0, 0)] + [(round(best[i]), round(best[i + 1])) for i in range(0, dim, 2)] + [(grid_size - 1, grid_size - 1)]
    print(f"\nCollision-Free Path Cost: {fitness[0]:.2f}")
    print(f"Robot Grid Waypoints: {path}")

if __name__ == "__main__":
    cs_2d_dynamic_grid()