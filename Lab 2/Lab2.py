import random

def objective_func(pos):
    # Minimize Sphere function: sum(x_i^2)
    return sum(x**2 for x in pos)

def pso():
    # Take user inputs
    num_particles = int(input("Enter number of particles (e.g., 30): "))
    dim = int(input("Enter number of dimensions (e.g., 2): "))
    iterations = int(input("Enter number of iterations (e.g., 100): "))
    w = float(input("Enter inertia weight w (e.g., 0.5): "))
    c1 = float(input("Enter cognitive coefficient c1 (e.g., 1.5): "))
    c2 = float(input("Enter social coefficient c2 (e.g., 1.5): "))
    low = float(input("Enter lower bound (e.g., -10): "))
    high = float(input("Enter upper bound (e.g., 10): "))

    positions = [[random.uniform(low, high) for _ in range(dim)] for _ in range(num_particles)]
    velocities = [[random.uniform(-1, 1) for _ in range(dim)] for _ in range(num_particles)]
    pbest_pos = [list(p) for p in positions]
    pbest_val = [objective_func(p) for p in positions]

    gbest_idx = pbest_val.index(min(pbest_val))
    gbest_pos = list(pbest_pos[gbest_idx])
    gbest_val = pbest_val[gbest_idx]

    for _ in range(iterations):
        for i in range(num_particles):
            val = objective_func(positions[i])
            if val < pbest_val[i]:
                pbest_val[i] = val
                pbest_pos[i] = list(positions[i])
                if val < gbest_val:
                    gbest_val = val
                    gbest_pos = list(positions[i])

            for d in range(dim):
                r1, r2 = random.random(), random.random()
                velocities[i][d] = (w * velocities[i][d] +
                                    c1 * r1 * (pbest_pos[i][d] - positions[i][d]) +
                                    c2 * r2 * (gbest_pos[d] - positions[i][d]))
                positions[i][d] += velocities[i][d]

    print(f"\nBest Position: {[round(x, 4) for x in gbest_pos]}, Min Value: {gbest_val:.6f}")

if __name__ == "__main__":
    pso()