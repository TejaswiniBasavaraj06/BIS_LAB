import random

def ga_vm_placement():
    num_vms = int(input("Enter number of VMs (e.g., 25): "))
    num_servers = int(input("Enter number of physical servers (e.g., 6): "))
    pop_size = int(input("Enter population size (e.g., 40): "))
    generations = int(input("Enter generations (e.g., 100): "))

    random.seed(42)
    # Each VM: (CPU cores, RAM GB, Bandwidth Mbps)
    vms = [(random.randint(1, 4), random.randint(2, 8), random.randint(50, 200)) for _ in range(num_vms)]
    # Each physical server capacity: (16 cores, 64 GB RAM, 1000 Mbps)
    servers = [(16, 64, 1000) for _ in range(num_servers)]

    def evaluate(chrom):
        usage = [[0, 0, 0] for _ in range(num_servers)]
        for vm_idx, srv_idx in enumerate(chrom):
            for r in range(3):
                usage[srv_idx][r] += vms[vm_idx][r]

        penalty = 0
        active = 0
        util_sum = 0.0
        for s in range(num_servers):
            if any(u > 0 for u in usage[s]):
                active += 1
            for r in range(3):
                if usage[s][r] > servers[s][r]:
                    penalty += (usage[s][r] - servers[s][r])
                util_sum += usage[s][r] / servers[s][r]

        if penalty > 0:
            return -1000.0 * penalty
        avg_util = (util_sum / (num_servers * 3)) * 100
        return avg_util - (active * 1.5)

    population = [[random.randint(0, num_servers - 1) for _ in range(num_vms)] for _ in range(pop_size)]
    best_sol, best_fit = None, float('-inf')

    for _ in range(generations):
        fits = [evaluate(c) for c in population]
        for c, f in zip(population, fits):
            if f > best_fit:
                best_fit, best_sol = f, c[:]

        new_pop = []
        while len(new_pop) < pop_size:
            p1 = population[max(random.sample(range(pop_size), 3), key=lambda i: fits[i])]
            p2 = population[max(random.sample(range(pop_size), 3), key=lambda i: fits[i])]
            pt = random.randint(1, num_vms - 1)
            c1 = p1[:pt] + p2[pt:]
            c2 = p2[:pt] + p1[pt:]
            for c in (c1, c2):
                if random.random() < 0.15:
                    c[random.randint(0, num_vms - 1)] = random.randint(0, num_servers - 1)
                new_pop.append(c)
        population = new_pop[:pop_size]

    print(f"\nBest Fitness Score: {best_fit:.2f}")
    print(f"Active Servers Used: {len(set(best_sol))}/{num_servers}")
    print(f"VM-to-Server Mapping: {best_sol}")

if __name__ == "__main__":
    ga_vm_placement()