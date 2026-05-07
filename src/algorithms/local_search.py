"""
Local Search Algorithms for TSP and Knapsack
"""
import random
from src.problems.tsp import tour_length, distance
from src.problems.knapsack import knapsack_value, greedy_start, items, CAPACITY


# ============= TSP Local Search =============

def two_opt_swap(tour, i, k):
    """Perform 2-opt swap on tour"""
    return tour[:i + 1] + tour[i + 1:k + 1][::-1] + tour[k + 1:]


def local_search_first_improvement(cities, tour=None):
    """
    Local Search with First Improvement strategy for TSP
    """
    n = len(cities)
    if tour is None:
        from src.algorithms.greedy import greedy_tsp_deterministic
        tour, _ = greedy_tsp_deterministic(cities)
    
    improved = True
    iterations = 0
    
    while improved:
        improved = False
        current_len = tour_length(tour, cities)
        for i in range(n - 1):
            for k in range(i + 2, n):
                new_tour = two_opt_swap(tour, i, k)
                if tour_length(new_tour, cities) < current_len:
                    tour = new_tour
                    improved = True
                    break
            if improved:
                break
        iterations += 1
    
    return tour, tour_length(tour, cities), iterations


def local_search_best_improvement(cities, tour=None):
    """
    Local Search with Best Improvement strategy for TSP
    """
    n = len(cities)
    if tour is None:
        from src.algorithms.greedy import greedy_tsp_deterministic
        tour, _ = greedy_tsp_deterministic(cities)
    
    improved = True
    iterations = 0
    
    while improved:
        improved = False
        best_delta = 0
        best_tour = tour
        current_len = tour_length(tour, cities)
        for i in range(n - 1):
            for k in range(i + 2, n):
                new_tour = two_opt_swap(tour, i, k)
                delta = current_len - tour_length(new_tour, cities)
                if delta > best_delta:
                    best_delta = delta
                    best_tour = new_tour
                    improved = True
        tour = best_tour
        iterations += 1
    
    return tour, tour_length(tour, cities), iterations


def steepest_descent_tsp(cities, tour=None):
    """
    Steepest Descent (Best Improvement) with full neighborhood search
    """
    return local_search_best_improvement(cities, tour)


# ============= Knapsack Local Search =============

def ls_knapsack_first_improvement(items, capacity):
    """
    Local Search with First Improvement for Knapsack
    """
    n = len(items)
    solution = greedy_start(items, capacity)
    current_val, _ = knapsack_value(solution, items, capacity)
    improved = True
    iterations = 0
    
    while improved:
        improved = False
        for i in range(n):
            neighbor = solution[:]
            neighbor[i] = 1 - neighbor[i]
            new_val, _ = knapsack_value(neighbor, items, capacity)
            if new_val > current_val:
                solution = neighbor
                current_val = new_val
                improved = True
                break
        iterations += 1
    
    val, wt = knapsack_value(solution, items, capacity)
    return solution, val, wt, iterations


def ls_knapsack_best_improvement(items, capacity):
    """
    Local Search with Best Improvement for Knapsack
    """
    n = len(items)
    solution = greedy_start(items, capacity)
    current_val, _ = knapsack_value(solution, items, capacity)
    improved = True
    iterations = 0
    
    while improved:
        improved = False
        best_neighbor = None
        best_val = current_val
        for i in range(n):
            neighbor = solution[:]
            neighbor[i] = 1 - neighbor[i]
            new_val, _ = knapsack_value(neighbor, items, capacity)
            if new_val > best_val:
                best_val = new_val
                best_neighbor = neighbor[:]
                improved = True
        if improved:
            solution = best_neighbor
            current_val = best_val
        iterations += 1
    
    val, wt = knapsack_value(solution, items, capacity)
    return solution, val, wt, iterations