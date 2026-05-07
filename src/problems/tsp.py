"""
TSP Problem Definition and Data Loading - Extended with larger instances
"""
import math
import urllib.request
import os
import random


def distance(c1, c2):
    """Calculate Euclidean distance between two cities"""
    return math.sqrt((c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2)


def tour_length(tour, cities):
    """Calculate total length of a tour"""
    n = len(tour)
    return sum(distance(cities[tour[i]], cities[tour[(i + 1) % n]]) for i in range(n))


def load_berlin52(data_dir="data/tsp"):
    """Load berlin52 dataset from TSPLIB"""
    os.makedirs(data_dir, exist_ok=True)
    filepath = os.path.join(data_dir, "berlin52.tsp")
    
    url = "https://raw.githubusercontent.com/mastqe/tsplib/master/berlin52.tsp"
    
    if not os.path.exists(filepath):
        print(f"Downloading berlin52.tsp...")
        urllib.request.urlretrieve(url, filepath)
        print("Download complete!")
    
    cities = []
    with open(filepath) as f:
        reading = False
        for line in f:
            line = line.strip()
            if line == "NODE_COORD_SECTION":
                reading = True
                continue
            if line == "EOF":
                break
            if reading and line:
                parts = line.split()
                if len(parts) >= 3:
                    cities.append((float(parts[1]), float(parts[2])))
    
    return cities


def generate_random_cities(n, min_coord=0, max_coord=1000, seed=42):
    """Generate random cities for TSP"""
    random.seed(seed)
    return [(random.uniform(min_coord, max_coord), 
             random.uniform(min_coord, max_coord)) 
            for _ in range(n)]


def load_kroA100(data_dir="data/tsp"):
    """Load kroA100 from TSPLIB (100 cities)"""
    os.makedirs(data_dir, exist_ok=True)
    filepath = os.path.join(data_dir, "kroA100.tsp")
    url = "https://raw.githubusercontent.com/mastqe/tsplib/master/kroA100.tsp"
    
    if not os.path.exists(filepath):
        print(f"Downloading kroA100.tsp...")
        urllib.request.urlretrieve(url, filepath)
        print("Download complete!")
    
    cities = []
    with open(filepath) as f:
        reading = False
        for line in f:
            line = line.strip()
            if line == "NODE_COORD_SECTION":
                reading = True
                continue
            if line == "EOF":
                break
            if reading and line:
                parts = line.split()
                if len(parts) >= 3:
                    cities.append((float(parts[1]), float(parts[2])))
    
    return cities


def load_kroB100(data_dir="data/tsp"):
    """Load kroB100 from TSPLIB (100 cities)"""
    os.makedirs(data_dir, exist_ok=True)
    filepath = os.path.join(data_dir, "kroB100.tsp")
    url = "https://raw.githubusercontent.com/mastqe/tsplib/master/kroB100.tsp"
    
    if not os.path.exists(filepath):
        print(f"Downloading kroB100.tsp...")
        urllib.request.urlretrieve(url, filepath)
        print("Download complete!")
    
    cities = []
    with open(filepath) as f:
        reading = False
        for line in f:
            line = line.strip()
            if line == "NODE_COORD_SECTION":
                reading = True
                continue
            if line == "EOF":
                break
            if reading and line:
                parts = line.split()
                if len(parts) >= 3:
                    cities.append((float(parts[1]), float(parts[2])))
    
    return cities


def load_or_generate_tsp(instance_name, data_dir="data/tsp"):
    """Load TSP instance or generate if not exists"""
    os.makedirs(data_dir, exist_ok=True)
    
    instances = {
        "berlin52": load_berlin52,
        "kroA100": load_kroA100,
        "kroB100": load_kroB100,
        "random50": lambda: generate_random_cities(50),
        "random100": lambda: generate_random_cities(100),
        "random200": lambda: generate_random_cities(200),
    }
    
    if instance_name in instances:
        print(f"Loading TSP instance: {instance_name}...")
        cities = instances[instance_name]()
        print(f"Loaded {len(cities)} cities")
        return cities
    else:
        print(f"Instance {instance_name} not found, using berlin52")
        return load_berlin52(data_dir)


def get_tsp_instance_info(cities):
    """Get information about TSP instance"""
    n = len(cities)
    # Calculate bounds
    all_distances = []
    for i in range(n):
        for j in range(i+1, n):
            all_distances.append(distance(cities[i], cities[j]))
    
    return {
        "num_cities": n,
        "min_distance": min(all_distances),
        "max_distance": max(all_distances),
        "avg_distance": sum(all_distances) / len(all_distances)
    }


def greedy_tsp_deterministic(cities):
    """Greedy deterministic algorithm for TSP"""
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


# For backward compatibility
def load_tsp_instance(instance_name, data_dir="data/tsp"):
    """Alias for load_or_generate_tsp"""
    return load_or_generate_tsp(instance_name, data_dir)