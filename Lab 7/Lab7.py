import random

def fitness_func(x):
    # Maximize f(x) = -x^2 + 12x
    return -(x**2) + 12 * x

def express_gene(chromosome, bounds):
    bit_str = ''.join(map(str, chromosome))
    int_val = int(bit_str, 2)
    max_int = (2 ** len(chromosome)) - 1
    return bounds[0] + (int_val / max_int) * (bounds[1] - bounds[0])

def gene_expression_algorithm():
    # Take user inputs
    pop_size = int(input("Enter population size (e.g., 20): "))
    gene_length = int(input("Enter gene/chromosome bit length (e.g., 12): "))
    generations = int(input("Enter number of generations (e.g., 50): "))
    crossover_rate = float(input("Enter crossover rate (0.0 to 1.0, e.g., 0.8): "))
    mutation_rate = float(input("Enter mutation rate (0.0 to 1.0, e.g., 0.05): "))
    low = float(input("Enter lower bound of variable x (e.g., 0): "))
    high = float(input("Enter upper bound of variable x (e.g., 15): "))

    population = [[random.randint(0, 1) for _ in range(gene_length)] for _ in range(pop_size)]
    best_phenotype = None
    best_fitness = float('-inf')
    k = min(3, pop_size)

    for _ in range(generations):
        phenotypes = [express_gene(chrom, (low, high)) for chrom in population]
        fitnesses = [fitness_func(p) for p in phenotypes]

        for pheno, fit in zip(phenotypes, fitnesses):
            if fit > best_fitness:
                best_fitness = fit
                best_phenotype = pheno

        new_population = []
        while len(new_population) < pop_size:
            idx1 = max(random.sample(range(pop_size), k), key=lambda i: fitnesses[i])
            idx2 = max(random.sample(range(pop_size), k), key=lambda i: fitnesses[i])
            p1, p2 = population[idx1][:], population[idx2][:]

            if random.random() < crossover_rate and gene_length > 1:
                pt = random.randint(1, gene_length - 1)
                c1 = p1[:pt] + p2[pt:]
                c2 = p2[:pt] + p1[pt:]
            else:
                c1, c2 = p1, p2

            c1 = [1 - g if random.random() < mutation_rate else g for g in c1]
            c2 = [1 - g if random.random() < mutation_rate else g for g in c2]

            new_population.extend([c1, c2])

        population = new_population[:pop_size]

    print(f"\nBest Expressed Solution: x = {best_phenotype:.4f}, Max Value = {best_fitness:.4f}")

if __name__ == "__main__":
    gene_expression_algorithm()