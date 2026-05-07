"""
Metaheuristic Algorithms: Simulated Annealing and Genetic Algorithm
"""
import random
import math
from src.problems.tsp import tour_length, distance
from src.problems.knapsack import knapsack_value, greedy_start, items, CAPACITY
from src.algorithms.local_search import two_opt_swap
from src.algorithms.greedy import greedy_tsp_deterministic


# ============= TSP Metaheuristics =============

def simulated_annealing_tsp(cities, T=10000, T_min=1, alpha=0.995, max_iter=10000):
    """
    Simulated Annealing for TSP
    """
    n = len(cities)
    tour, _ = greedy_tsp_deterministic(cities)
    current_len = tour_length(tour, cities)
    best_tour = tour[:]
    best_len = current_len
    T_curr = T
    
    for iteration in range(max_iter):
        i, k = sorted(random.sample(range(n), 2))
        new_tour = two_opt_swap(tour, i, k)
        new_len = tour_length(new_tour, cities)
        delta = new_len - current_len
        
        if delta < 0 or random.random() < math.exp(-delta / T_curr):
            tour = new_tour
            current_len = new_len
        
        if current_len < best_len:
            best_tour = tour[:]
            best_len = current_len
        
        T_curr *= alpha
        if T_curr < T_min:
            break
    
    return best_tour, best_len, iteration + 1


def genetic_tsp(cities, pop_size=80, generations=500, mutation_rate=0.02):
    """
    Genetic Algorithm for TSP
    """
    n = len(cities)

    def create_individual():
        ind = list(range(n))
        random.shuffle(ind)
        return ind

    def fitness(tour):
        return 1 / tour_length(tour, cities)

    def ordered_crossover(p1, p2):
        a, b = sorted(random.sample(range(n), 2))
        child = [-1] * n
        child[a:b] = p1[a:b]
        fill = [g for g in p2 if g not in child]
        idx = 0
        for i in range(n):
            if child[i] == -1:
                child[i] = fill[idx]
                idx += 1
        return child

    def mutate(tour):
        if random.random() < mutation_rate:
            i, j = random.sample(range(n), 2)
            tour[i], tour[j] = tour[j], tour[i]
        return tour

    def tournament_select(pop, k=3):
        return max(random.sample(pop, k), key=fitness)

    greedy_sol, _ = greedy_tsp_deterministic(cities)
    population = [create_individual() for _ in range(pop_size - 1)] + [greedy_sol]
    best_tour = min(population, key=lambda t: tour_length(t, cities))
    best_len = tour_length(best_tour, cities)

    for gen in range(generations):
        new_pop = []
        for _ in range(pop_size):
            p1 = tournament_select(population)
            p2 = tournament_select(population)
            child = mutate(ordered_crossover(p1, p2))
            new_pop.append(child)
        population = new_pop
        current_best = min(population, key=lambda t: tour_length(t, cities))
        current_len = tour_length(current_best, cities)
        if current_len < best_len:
            best_len = current_len
            best_tour = current_best[:]

    return best_tour, best_len, generations


# ============= Knapsack Metaheuristics =============

def sa_knapsack(items, capacity, T=500, T_min=0.1, alpha=0.98, max_iter=5000):
    """
    Simulated Annealing for Knapsack
    """
    n = len(items)
    solution = greedy_start(items, capacity)
    current_val, _ = knapsack_value(solution, items, capacity)
    best_sol = solution[:]
    best_val = current_val
    T_curr = T
    
    for iteration in range(max_iter):
        i = random.randint(0, n - 1)
        neighbor = solution[:]
        neighbor[i] = 1 - neighbor[i]
        new_val, _ = knapsack_value(neighbor, items, capacity)
        delta = new_val - current_val
        
        if delta > 0 or random.random() < math.exp(delta / T_curr):
            solution = neighbor
            current_val = new_val
        
        if current_val > best_val:
            best_val = current_val
            best_sol = solution[:]
        
        T_curr *= alpha
        if T_curr < T_min:
            break
    
    val, wt = knapsack_value(best_sol, items, capacity)
    return best_sol, val, wt, iteration + 1


def ga_knapsack(items, capacity, pop_size=60, generations=300, mutation_rate=0.05):
    """
    Genetic Algorithm for Knapsack
    """
    n = len(items)

    def fitness(sol):
        val, _ = knapsack_value(sol, items, capacity)
        return val

    def crossover(p1, p2):
        point = random.randint(1, n - 1)
        return p1[:point] + p2[point:]

    def mutate(sol):
        sol = sol[:]
        for i in range(n):
            if random.random() < mutation_rate:
                sol[i] = 1 - sol[i]
        return sol

    def tournament(pop, k=3):
        return max(random.sample(pop, k), key=fitness)

    greedy_sol = greedy_start(items, capacity)
    population = [[random.randint(0, 1) for _ in range(n)] for _ in range(pop_size - 1)] + [greedy_sol]
    best_sol = max(population, key=fitness)
    best_val = fitness(best_sol)

    for gen in range(generations):
        new_pop = []
        for _ in range(pop_size):
            p1 = tournament(population)
            p2 = tournament(population)
            child = mutate(crossover(p1, p2))
            new_pop.append(child)
        population = new_pop
        current_best = max(population, key=fitness)
        current_val = fitness(current_best)
        if current_val > best_val:
            best_val = current_val
            best_sol = current_best[:]

    val, wt = knapsack_value(best_sol, items, capacity)
    return best_sol, val, wt, generations