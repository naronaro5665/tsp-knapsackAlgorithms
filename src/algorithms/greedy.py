"""
Greedy Algorithms for TSP and Knapsack
"""
import random
from src.problems.tsp import tour_length, distance
from src.problems.knapsack import knapsack_value, greedy_start, items, CAPACITY


# ============= TSP Greedy Algorithms =============

def greedy_tsp_deterministic(cities):
    """
    Greedy deterministic algorithm for TSP
    """
    n = len(cities)
    visited = [False] * n
    tour = [0]
    visited[0] = True
    
    for _ in range(n - 1):
        current = tour[-1]
        nearest, min_dist = None, float('inf')
        for j in range(n):
            if not visited[j]:
                d = distance(cities[current], cities[j])
                if d < min_dist:
                    min_dist = d
                    nearest = j
        tour.append(nearest)
        visited[nearest] = True
    
    return tour, tour_length(tour, cities)


def greedy_tsp_random_start(cities, runs=10):
    """
    Greedy algorithm with random starting cities
    """
    n = len(cities)
    best_tour = None
    best_length = float('inf')
    
    for start in random.sample(range(n), min(runs, n)):
        visited = [False] * n
        tour = [start]
        visited[start] = True
        
        for _ in range(n - 1):
            current = tour[-1]
            nearest, min_dist = None, float('inf')
            for j in range(n):
                if not visited[j]:
                    d = distance(cities[current], cities[j])
                    if d < min_dist:
                        min_dist = d
                        nearest = j
            tour.append(nearest)
            visited[nearest] = True
        
        length = tour_length(tour, cities)
        if length < best_length:
            best_length = length
            best_tour = tour[:]
    
    return best_tour, best_length


# ============= Knapsack Greedy Algorithms =============

def greedy_knapsack_deterministic(items, capacity):
    """
    Greedy deterministic for knapsack (value/weight ratio)
    """
    n = len(items)
    indexed = sorted(range(n), key=lambda i: items[i][1] / items[i][0], reverse=True)
    solution = [0] * n
    remaining = capacity
    for i in indexed:
        w, v = items[i]
        if w <= remaining:
            solution[i] = 1
            remaining -= w
    val, wt = knapsack_value(solution, items, capacity)
    return solution, val, wt


def greedy_knapsack_nondeterministic(items, capacity, runs=50):
    """
    Greedy non-deterministic for knapsack (random order)
    """
    n = len(items)
    best_sol, best_val = [0] * n, 0
    for _ in range(runs):
        solution = [0] * n
        remaining = capacity
        available = list(range(n))
        random.shuffle(available)
        for i in available:
            w, v = items[i]
            if w <= remaining:
                solution[i] = 1
                remaining -= w
        val, wt = knapsack_value(solution, items, capacity)
        if val > best_val:
            best_val = val
            best_sol = solution[:]
    val, wt = knapsack_value(best_sol, items, capacity)
    return best_sol, val, wt


def greedy_knapsack_by_weight(items, capacity):
    """
    Greedy by weight (lightest first)
    """
    n = len(items)
    indexed = sorted(range(n), key=lambda i: items[i][0])
    solution = [0] * n
    remaining = capacity
    for i in indexed:
        w, v = items[i]
        if w <= remaining:
            solution[i] = 1
            remaining -= w
    val, wt = knapsack_value(solution, items, capacity)
    return solution, val, wt


def greedy_knapsack_by_value(items, capacity):
    """
    Greedy by value (highest value first)
    """
    n = len(items)
    indexed = sorted(range(n), key=lambda i: items[i][1], reverse=True)
    solution = [0] * n
    remaining = capacity
    for i in indexed:
        w, v = items[i]
        if w <= remaining:
            solution[i] = 1
            remaining -= w
    val, wt = knapsack_value(solution, items, capacity)
    return solution, val, wt