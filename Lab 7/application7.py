import random

def gea_flowshop():
    num_jobs = int(input("Enter number of jobs (e.g., 12): "))
    num_machines = int(input("Enter number of sequential machines (e.g., 4): "))
    pop_size = int(input("Enter population size (e.g., 30): "))
    generations = int(input("Enter generations (e.g., 100): "))

    random.seed(21)
    proc_time = [[random.randint(5, 20) for _ in range(num_machines)] for _ in range(num_jobs)]
    setup_time = [[0 if i == j else random.randint(1, 6) for j in range(num_jobs)] for i in range(num_jobs)]

    def express_sequence(gene_seq):
        return sorted(range(num_jobs), key=lambda i: gene_seq[i])

    def calc_makespan(seq):
        m_free = [0] * num_machines
        for idx, job in enumerate(seq):
            setup = 0 if idx == 0 else setup_time[seq[idx - 1]][job]
            for m in range(num_machines):
                prev_m_done = 0 if m == 0 else m_free[m - 1]
                start = max(m_free[m] + setup, prev_m_done)
                m_free[m] = start + proc_time[job][m]
        return m_free[-1]

    population = [[random.random() for _ in range(num_jobs)] for _ in range(pop_size)]
    best_seq, best_cmax = None, float('inf')

    for _ in range(generations):
        sequences = [express_sequence(g) for g in population]
        makespans = [calc_makespan(s) for s in sequences]

        for s, cmax in zip(sequences, makespans):
            if cmax < best_cmax:
                best_cmax, best_seq = cmax, s

        new_pop = []
        while len(new_pop) < pop_size:
            p1 = population[min(random.sample(range(pop_size), 3), key=lambda i: makespans[i])]
            p2 = population[min(random.sample(range(pop_size), 3), key=lambda i: makespans[i])]
            pt = random.randint(1, num_jobs - 1)
            c1, c2 = p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]
            for c in (c1, c2):
                if random.random() < 0.2:
                    c[random.randint(0, num_jobs - 1)] = random.random()
                new_pop.append(c)
        population = new_pop[:pop_size]

    print(f"\nMinimum Makespan (C_max): {best_cmax} time units")
    print(f"Optimal Job Permutation: {best_seq}")

if __name__ == "__main__":
    gea_flowshop()