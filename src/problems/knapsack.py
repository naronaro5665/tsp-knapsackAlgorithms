"""
Knapsack Problem Definition - Extended with larger instances
Auto-generates JSON files for all instances
"""
import random
import os
import json

# ============= Original Small Instance =============
CAPACITY_SMALL = 500

items_small = [
    (10, 60), (20, 100), (30, 120), (15, 80), (25, 90),
    (35, 150), (5, 30), (40, 200), (12, 50), (18, 75),
    (22, 95), (28, 110), (8, 45), (45, 180), (16, 70),
    (33, 140), (7, 35), (50, 210), (14, 65), (26, 105),
]  # (weight, value)

# ============= Medium Instance (50 items) =============
CAPACITY_MEDIUM = 1000

items_medium = [
    (23, 92), (31, 57), (29, 49), (44, 68), (53, 60),
    (38, 43), (63, 67), (85, 84), (89, 87), (82, 72),
    (6, 17), (11, 37), (13, 39), (15, 47), (17, 53),
    (19, 59), (21, 61), (25, 67), (27, 71), (33, 73),
    (35, 79), (37, 83), (41, 89), (43, 97), (47, 101),
    (51, 103), (55, 107), (59, 109), (61, 113), (65, 127),
    (67, 131), (71, 137), (73, 139), (77, 149), (79, 151),
    (83, 157), (87, 163), (91, 167), (93, 173), (97, 179),
    (12, 31), (14, 41), (16, 43), (18, 47), (20, 53),
    (22, 59), (24, 61), (26, 67), (28, 71), (30, 73),
]

# ============= Large Instance (100 items) =============
CAPACITY_LARGE = 2000

random.seed(42)
items_large = [
    (54, 135), (95, 182), (36, 121), (39, 164), (61, 172),
    (19, 85), (25, 113), (87, 198), (44, 156), (28, 118),
    (15, 79), (76, 189), (42, 148), (31, 129), (58, 168),
    (12, 67), (68, 177), (33, 139), (47, 158), (21, 95),
    (63, 175), (29, 124), (82, 195), (38, 145), (17, 83),
    (72, 183), (45, 152), (26, 115), (59, 171), (14, 73),
    (67, 176), (35, 138), (49, 162), (23, 105), (78, 192),
    (11, 63), (65, 174), (32, 132), (52, 165), (18, 87),
    (71, 181), (41, 149), (27, 119), (62, 173), (16, 81),
    (74, 186), (43, 151), (24, 109), (56, 167), (13, 71),
    (69, 179), (37, 142), (48, 159), (22, 99), (79, 193),
    (10, 59), (66, 175), (34, 135), (55, 166), (20, 91),
    (73, 184), (42, 150), (25, 112), (64, 174), (15, 77),
    (77, 189), (44, 153), (28, 121), (57, 168), (12, 69),
    (70, 180), (38, 143), (51, 164), (19, 89), (81, 194),
    (9, 55), (68, 178), (33, 134), (53, 165), (17, 83),
    (75, 187), (40, 147), (26, 116), (60, 172), (14, 75),
    (80, 195), (45, 154), (30, 126), (58, 169), (11, 65),
    (84, 199), (46, 157), (29, 123), (61, 173), (13, 71),
]

# ============= Very Large Instance (200 items) =============
CAPACITY_XLARGE = 5000

random.seed(123)
items_xlarge = [
    (random.randint(10, 100), random.randint(20, 300))
    for _ in range(200)
]

# Fix the random values to be consistent
random.seed(123)
items_xlarge_fixed = []
for _ in range(200):
    w = random.randint(10, 100)
    v = random.randint(20, 300)
    items_xlarge_fixed.append((w, v))
items_xlarge = items_xlarge_fixed


# ============= Auto-save functions =============

def save_instance_to_file(items, capacity, name, data_dir="data/knapsack"):
    """Save knapsack instance to JSON file automatically"""
    os.makedirs(data_dir, exist_ok=True)
    
    instance_data = {
        "name": f"knapsack_{name}",
        "capacity": capacity,
        "num_items": len(items),
        "items": [{"weight": w, "value": v} for w, v in items]
    }
    
    filepath = os.path.join(data_dir, f"knapsack_{name}.json")
    with open(filepath, 'w') as f:
        json.dump(instance_data, f, indent=2)
    
    return filepath


def auto_save_all_instances(data_dir="data/knapsack"):
    """Automatically save all knapsack instances to JSON files"""
    instances = [
        (items_small, CAPACITY_SMALL, "small"),
        (items_medium, CAPACITY_MEDIUM, "medium"),
        (items_large, CAPACITY_LARGE, "large"),
        (items_xlarge, CAPACITY_XLARGE, "xlarge"),
    ]
    
    saved_files = []
    for items, capacity, name in instances:
        filepath = save_instance_to_file(items, capacity, name, data_dir)
        saved_files.append(filepath)
        print(f"✓ Auto-saved: {filepath}")
    
    return saved_files


def load_instance_from_file(size="small", data_dir="data/knapsack"):
    """Load knapsack instance from JSON file, auto-generate if not exists"""
    filepath = os.path.join(data_dir, f"knapsack_{size}.json")
    
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            data = json.load(f)
        items = [(item["weight"], item["value"]) for item in data["items"]]
        return items, data["capacity"]
    
    # If file doesn't exist, generate from memory and save
    instances = {
        "small": (items_small, CAPACITY_SMALL),
        "medium": (items_medium, CAPACITY_MEDIUM),
        "large": (items_large, CAPACITY_LARGE),
        "xlarge": (items_xlarge, CAPACITY_XLARGE),
    }
    
    if size in instances:
        items, capacity = instances[size]
        save_instance_to_file(items, capacity, size, data_dir)
        return items, capacity
    
    raise ValueError(f"Unknown instance size: {size}")


def get_problem_instance(size="small", auto_save=True):
    """Get problem instance by size, with optional auto-save"""
    instances = {
        "small": (items_small, CAPACITY_SMALL),
        "medium": (items_medium, CAPACITY_MEDIUM),
        "large": (items_large, CAPACITY_LARGE),
        "xlarge": (items_xlarge, CAPACITY_XLARGE),
    }
    
    if size not in instances:
        print(f"Size {size} not found, using small")
        size = "small"
    
    items, capacity = instances[size]
    
    if auto_save:
        save_instance_to_file(items, capacity, size)
    
    return items, capacity


# ============= Helper Functions =============

def knapsack_value(solution, items, capacity):
    """Calculate value and weight of a knapsack solution"""
    total_weight = sum(items[i][0] for i in range(len(items)) if solution[i])
    total_value = sum(items[i][1] for i in range(len(items)) if solution[i])
    if total_weight > capacity:
        return 0, total_weight
    return total_value, total_weight


def greedy_start(items, capacity):
    """Generate initial greedy solution for knapsack"""
    n = len(items)
    indexed = sorted(range(n), key=lambda i: items[i][1] / items[i][0], reverse=True)
    sol = [0] * n
    rem = capacity
    for i in indexed:
        if items[i][0] <= rem:
            sol[i] = 1
            rem -= items[i][0]
    return sol


def print_instance_info(size="small"):
    """Print information about an instance"""
    items, capacity = get_problem_instance(size, auto_save=False)
    print(f"\n📊 Knapsack Instance: {size.upper()}")
    print(f"   - Items: {len(items)}")
    print(f"   - Capacity: {capacity}")
    print(f"   - Weight range: {min(w for w,_ in items)} - {max(w for w,_ in items)}")
    print(f"   - Value range: {min(v for _,v in items)} - {max(v for _,v in items)}")
    print(f"   - Value/Weight ratio range: {min(v/w for w,v in items):.2f} - {max(v/w for w,v in items):.2f}")


# Default export (small instance for backward compatibility)
items = items_small
CAPACITY = CAPACITY_SMALL


# Auto-save when module is imported
if __name__ != "__main__":
    # This will run when the module is imported
    auto_save_all_instances()