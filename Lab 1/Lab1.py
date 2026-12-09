import random

def fitness_func(x):
    # Maximize f(x) = -x^2 + 10x
    return -(x**2) + 10 * x

def genetic_algorithm():
    # Take user inputs
    pop_size = int(input("Enter population size (e.g., 20): "))
    generations = int(input("Enter number of generations (e.g., 50): "))
    crossover_rate = float(input("Enter crossover rate (0.0 to 1.0, e.g., 0.8): "))
    mutation_rate = float(input("Enter mutation rate (0.0 to 1.0, e.g., 0.1): "))
    low = float(input("Enter lower bound of search space (e.g., -10): "))
    high = float(input("Enter upper bound of search space (e.g., 20): "))

    population = [random.uniform(low, high) for _ in range(pop_size)]
    best_sol = None
    best_fit = float('-inf')

    for _ in range(generations):
        fitnesses = [fitness_func(ind) for ind in population]
        for ind, fit in zip(population, fitnesses):
            if fit > best_fit:
                best_fit = fit
                best_sol = ind

        new_population = []
        k = min(3, pop_size)
        while len(new_population) < pop_size:
            p1 = max(random.sample(population, k), key=fitness_func)
            p2 = max(random.sample(population, k), key=fitness_func)

            if random.random() < crossover_rate:
                alpha = random.random()
                c1 = alpha * p1 + (1 - alpha) * p2
                c2 = alpha * p2 + (1 - alpha) * p1
            else:
                c1, c2 = p1, p2

            if random.random() < mutation_rate:
                c1 += random.gauss(0, 0.5)
            if random.random() < mutation_rate:
                c2 += random.gauss(0, 0.5)

            new_population.extend([c1, c2])

        population = new_population[:pop_size]

    print(f"\nBest Solution: x = {best_sol:.4f}, Max Value = {best_fit:.4f}")

if __name__ == "__main__":
    genetic_algorithm()