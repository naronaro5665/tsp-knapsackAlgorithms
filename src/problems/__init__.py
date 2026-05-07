"""
Problems Module - TSP and Knapsack problems with multiple instance sizes
"""
from src.problems.tsp import (
    load_berlin52,
    load_kroA100,
    load_kroB100,
    generate_random_cities,
    load_or_generate_tsp,
    load_tsp_instance,
    get_tsp_instance_info,
    distance,
    tour_length,
    greedy_tsp_deterministic
)

from src.problems.knapsack import (
    knapsack_value,
    greedy_start,
    get_problem_instance,
    save_instance_to_file,
    load_instance_from_file,
    auto_save_all_instances,
    print_instance_info,
    items_small,
    items_medium,
    items_large,
    items_xlarge,
    CAPACITY_SMALL,
    CAPACITY_MEDIUM,
    CAPACITY_LARGE,
    CAPACITY_XLARGE,
    items,
    CAPACITY
)

__all__ = [
    # TSP
    'load_berlin52',
    'load_kroA100',
    'load_kroB100',
    'generate_random_cities',
    'load_or_generate_tsp',
    'load_tsp_instance',
    'get_tsp_instance_info',
    'distance',
    'tour_length',
    'greedy_tsp_deterministic',
    # Knapsack
    'knapsack_value',
    'greedy_start',
    'get_problem_instance',
    'save_instance_to_file',
    'load_instance_from_file',
    'auto_save_all_instances',
    'print_instance_info',
    'items_small',
    'items_medium',
    'items_large',
    'items_xlarge',
    'CAPACITY_SMALL',
    'CAPACITY_MEDIUM',
    'CAPACITY_LARGE',
    'CAPACITY_XLARGE',
    'items',
    'CAPACITY'
]