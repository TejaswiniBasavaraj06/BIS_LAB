import random

def objective_func(pos):
    # Minimize f(x) = sum(x_i^2)
    return sum(x**2 for x in pos)

def gwo():
    # Take user inputs
    num_wolves = int(input("Enter number of wolves (minimum 3, e.g., 20): "))
    dim = int(input("Enter number of dimensions (e.g., 2): "))
    iterations = int(input("Enter number of iterations (e.g., 100): "))
    low = float(input("Enter lower bound (e.g., -10): "))
    high = float(input("Enter upper bound (e.g., 10): "))

    wolves = [[random.uniform(low, high) for _ in range(dim)] for _ in range(num_wolves)]

    for t in range(iterations):
        wolves.sort(key=objective_func)
        alpha, beta, delta = wolves[0], wolves[1], wolves[2]

        a = 2 - t * (2 / iterations)

        for i in range(num_wolves):
            new_pos = []
            for d in range(dim):
                r1, r2 = random.random(), random.random()
                A1, C1 = 2 * a * r1 - a, 2 * r2
                X1 = alpha[d] - A1 * abs(C1 * alpha[d] - wolves[i][d])

                r1, r2 = random.random(), random.random()
                A2, C2 = 2 * a * r1 - a, 2 * r2
                X2 = beta[d] - A2 * abs(C2 * beta[d] - wolves[i][d])

                r1, r2 = random.random(), random.random()
                A3, C3 = 2 * a * r1 - a, 2 * r2
                X3 = delta[d] - A3 * abs(C3 * delta[d] - wolves[i][d])

                new_pos.append((X1 + X2 + X3) / 3.0)
            wolves[i] = new_pos

    best_wolf = min(wolves, key=objective_func)
    print(f"\nAlpha Wolf Position: {[round(x, 4) for x in best_wolf]}, Min Fitness: {objective_func(best_wolf):.6f}")

if __name__ == "__main__":
    gwo()