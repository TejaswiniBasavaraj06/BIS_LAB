import random
import math

def rastrigin(x):
    n = len(x)
    return 10 * n + sum(xi**2 - 10 * math.cos(2 * math.pi * xi) for xi in x)

def pso_rastrigin():
    dim = int(input("Enter dimensions (e.g., 10): "))
    num_particles = int(input("Enter number of particles (e.g., 50): "))
    max_evals = int(input("Enter max function evaluations (e.g., 5000): "))

    low, high = -5.12, 5.12
    c1, c2 = 1.49, 1.49
    max_iters = max_evals // num_particles

    pos = [[random.uniform(low, high) for _ in range(dim)] for _ in range(num_particles)]
    vel = [[random.uniform(-1, 1) for _ in range(dim)] for _ in range(num_particles)]
    pbest_pos = [p[:] for p in pos]
    pbest_val = [rastrigin(p) for p in pos]
    evals = num_particles

    gbest_idx = pbest_val.index(min(pbest_val))
    gbest_pos = pbest_pos[gbest_idx][:]
    gbest_val = pbest_val[gbest_idx]

    for it in range(max_iters):
        if evals >= max_evals or gbest_val <= 1e-4:
            break
        w = 0.9 - 0.5 * (it / max_iters)
        for i in range(num_particles):
            if evals >= max_evals:
                break
            for d in range(dim):
                r1, r2 = random.random(), random.random()
                vel[i][d] = w * vel[i][d] + c1 * r1 * (pbest_pos[i][d] - pos[i][d]) + c2 * r2 * (gbest_pos[d] - pos[i][d])
                pos[i][d] = max(low, min(high, pos[i][d] + vel[i][d]))

            val = rastrigin(pos[i])
            evals += 1
            if val < pbest_val[i]:
                pbest_val[i] = val
                pbest_pos[i] = pos[i][:]
                if val < gbest_val:
                    gbest_val = val
                    gbest_pos = pos[i][:]

    print(f"\nEvaluations Used: {evals}/{max_evals}")
    print(f"Minimum Rastrigin Value: {gbest_val:.6f}")
    print(f"Best Coordinates: {[round(v, 4) for v in gbest_pos]}")

if __name__ == "__main__":
    pso_rastrigin()