"""
Main entry point for Optimization Algorithms Project
Auto-generates all data files and saves results
"""
import time
import sys
import os
import argparse
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import directly from modules to avoid circular imports
from src.problems.tsp import load_or_generate_tsp, get_tsp_instance_info, greedy_tsp_deterministic
from src.problems.knapsack import (
    get_problem_instance,
    auto_save_all_instances,
    print_instance_info,
    items_small, items_medium, items_large, items_xlarge,
    CAPACITY_SMALL, CAPACITY_MEDIUM, CAPACITY_LARGE, CAPACITY_XLARGE
)

# Import algorithms
from src.algorithms.greedy import greedy_knapsack_deterministic, greedy_knapsack_nondeterministic
from src.algorithms.local_search import (
    ls_knapsack_first_improvement, 
    ls_knapsack_best_improvement,
    local_search_first_improvement,
    local_search_best_improvement
)
from src.algorithms.metaheuristics import (
    sa_knapsack, 
    ga_knapsack,
    simulated_annealing_tsp,
    genetic_tsp
)


def setup_directories():
    """Create necessary directories if they don't exist"""
    directories = [
        "data",
        "data/tsp", 
        "data/knapsack",
        "results",           # مجلد النتائج
        "results/tsp",       # نتائج TSP
        "results/knapsack",  # نتائج Knapsack
        "logs"               # مجلد للتقارير
    ]
    
    print("\n📁 Setting up directories...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"   ✓ {directory}/")
    
    # Create .gitkeep file if not exists
    gitkeep_path = "data/knapsack/.gitkeep"
    if not os.path.exists(gitkeep_path):
        with open(gitkeep_path, 'w') as f:
            f.write("# This directory contains auto-generated knapsack instance files\n")
            f.write("# Files are created automatically when running the program\n")
        print(f"   ✓ {gitkeep_path}")
    
    print("   ✅ All directories ready!\n")


def auto_generate_all_data():
    """Auto-generate all data files"""
    print("🔄 Auto-generating data files...")
    
    # Generate knapsack JSON files
    print("\n   📦 Knapsack instances:")
    saved_files = auto_save_all_instances()
    
    # Print instance info
    for size in ["small", "medium", "large", "xlarge"]:
        print_instance_info(size)
    
    print("\n   ✅ All knapsack instances saved to data/knapsack/")


def print_header(title, width=60):
    print("\n" + "=" * width)
    print(f"  {title}")
    print("=" * width)


def save_tsp_results(instance_name, results, elapsed_time):
    """Save TSP results to file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"results/tsp/tsp_{instance_name}_{timestamp}.json"
    
    data = {
        "problem": "TSP",
        "instance": instance_name,
        "timestamp": timestamp,
        "datetime": datetime.now().isoformat(),
        "results": results,
        "total_time_ms": elapsed_time
    }
    
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    
    # Also save as CSV for easy viewing
    csv_filename = f"results/tsp/tsp_{instance_name}_{timestamp}.csv"
    with open(csv_filename, 'w') as f:
        f.write("Algorithm,Length,Iterations,Time(ms)\n")
        for r in results:
            f.write(f"{r['algorithm']},{r['length']},{r['iterations']},{r['time_ms']:.2f}\n")
    
    return filename, csv_filename


def save_knapsack_results(size_name, results, elapsed_time):
    """Save Knapsack results to file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"results/knapsack/knapsack_{size_name}_{timestamp}.json"
    
    data = {
        "problem": "Knapsack",
        "instance_size": size_name,
        "timestamp": timestamp,
        "datetime": datetime.now().isoformat(),
        "results": results,
        "total_time_ms": elapsed_time
    }
    
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    
    # Also save as CSV
    csv_filename = f"results/knapsack/knapsack_{size_name}_{timestamp}.csv"
    with open(csv_filename, 'w') as f:
        f.write("Algorithm,Value,Weight,Time(ms),Iterations\n")
        for r in results:
            f.write(f"{r['algorithm']},{r['value']},{r['weight']},{r['time_ms']:.2f},{r.get('iterations', '-')}\n")
    
    return filename, csv_filename


def save_summary_report(all_results):
    """Save summary report of all runs"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"logs/summary_report_{timestamp}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("OPTIMIZATION ALGORITHMS PROJECT - SUMMARY REPORT\n")
        f.write(f"Generated: {datetime.now().isoformat()}\n")
        f.write("=" * 80 + "\n\n")
        
        for problem, data in all_results.items():
            f.write(f"\n{'='*80}\n")
            f.write(f"PROBLEM: {problem.upper()}\n")
            f.write(f"{'='*80}\n")
            
            if problem == "tsp":
                for result in data:
                    f.write(f"\nInstance: {result['instance']}\n")
                    f.write(f"Time: {result['total_time_ms']:.2f} ms\n")
                    f.write("-" * 50 + "\n")
                    f.write(f"{'Algorithm':<20} {'Length':>12} {'Time(ms)':>10}\n")
                    f.write("-" * 50 + "\n")
                    for algo in result['results']:
                        f.write(f"{algo['algorithm']:<20} {algo['length']:>12.2f} {algo['time_ms']:>10.2f}\n")
            
            elif problem == "knapsack":
                for result in data:
                    f.write(f"\nInstance Size: {result['size']}\n")
                    f.write(f"Time: {result['total_time_ms']:.2f} ms\n")
                    f.write("-" * 60 + "\n")
                    f.write(f"{'Algorithm':<20} {'Value':>8} {'Weight':>12} {'Time(ms)':>10}\n")
                    f.write("-" * 60 + "\n")
                    for algo in result['results']:
                        f.write(f"{algo['algorithm']:<20} {algo['value']:>8} {algo['weight']:>12} {algo['time_ms']:>10.2f}\n")
    
    return filename


def run_tsp(instance="berlin52", save=True):
    """Run TSP algorithms on specified instance and save results"""
    print_header(f"TSP - {instance.upper()} Instance", 70)
    
    results = []
    total_start = time.time()
    
    try:
        cities = load_or_generate_tsp(instance)
        info = get_tsp_instance_info(cities)
        print(f"\nInstance Info: {info['num_cities']} cities")
        print(f"Distance range: {info['min_distance']:.2f} - {info['max_distance']:.2f}")
    except Exception as e:
        print(f"Error loading data: {e}")
        return None
    
    greedy_tour, greedy_len = greedy_tsp_deterministic(cities)
    
    algorithms = [
        ("Greedy Det", lambda: greedy_tsp_deterministic(cities)),
        ("LS First", lambda: local_search_first_improvement(cities, tour=greedy_tour[:])),
        ("LS Best", lambda: local_search_best_improvement(cities, tour=greedy_tour[:])),
        ("SA", lambda: simulated_annealing_tsp(cities)),
        ("GA", lambda: genetic_tsp(cities)),
    ]
    
    print(f"\n{'Algorithm':<16} {'Length':>12} {'Iters':>8} {'Time(ms)':>10}")
    print("-" * 52)
    
    for name, func in algorithms:
        t0 = time.time()
        result = func()
        elapsed = (time.time() - t0) * 1000
        
        if name == "Greedy Det":
            length = result[1]
            iters = "-"
        else:
            length = result[1]
            iters = result[2] if len(result) > 2 else "-"
        
        print(f"{name:<16} {length:>12.2f} {str(iters):>8} {elapsed:>10.2f}")
        
        results.append({
            "algorithm": name,
            "length": length,
            "iterations": iters,
            "time_ms": elapsed
        })
    
    total_time = (time.time() - total_start) * 1000
    
    if save:
        json_file, csv_file = save_tsp_results(instance, results, total_time)
        print(f"\n💾 Results saved to:")
        print(f"   JSON: {json_file}")
        print(f"   CSV:  {csv_file}")
    
    return {
        "instance": instance,
        "results": results,
        "total_time_ms": total_time
    }


def run_knapsack(size="small", save=True):
    """Run knapsack algorithms on specified instance size and save results"""
    print_header(f"Knapsack - {size.upper()} Instance", 70)
    
    results = []
    total_start = time.time()
    
    # Get instance (auto-saves if not exists)
    items, capacity = get_problem_instance(size, auto_save=True)
    num_items = len(items)
    
    print(f"\nInstance: {num_items} items, Capacity: {capacity}")
    print(f"Value/Weight ratio range: {min(v/w for w,v in items):.2f} - {max(v/w for w,v in items):.2f}")
    
    algorithms = [
        ("Greedy Det", lambda: greedy_knapsack_deterministic(items, capacity)),
        ("Greedy NonDet", lambda: greedy_knapsack_nondeterministic(items, capacity, runs=30)),
        ("LS First", lambda: ls_knapsack_first_improvement(items, capacity)),
        ("LS Best", lambda: ls_knapsack_best_improvement(items, capacity)),
        ("SA", lambda: sa_knapsack(items, capacity)),
        ("GA", lambda: ga_knapsack(items, capacity)),
    ]
    
    print(f"\n{'Algorithm':<16} {'Value':>8} {'Weight':>12} {'Time(ms)':>10}")
    print("-" * 52)
    
    for name, func in algorithms:
        t0 = time.time()
        result = func()
        elapsed = (time.time() - t0) * 1000
        
        if len(result) == 4:
            sol, val, wt, iters = result
        else:
            sol, val, wt = result
            iters = "-"
        
        print(f"{name:<16} {val:>8} {str(wt)+'/'+str(capacity):>12} {elapsed:>10.2f}")
        
        results.append({
            "algorithm": name,
            "value": val,
            "weight": wt,
            "capacity": capacity,
            "iterations": iters,
            "time_ms": elapsed
        })
    
    total_time = (time.time() - total_start) * 1000
    
    if save:
        json_file, csv_file = save_knapsack_results(size, results, total_time)
        print(f"\n💾 Results saved to:")
        print(f"   JSON: {json_file}")
        print(f"   CSV:  {csv_file}")
    
    return {
        "size": size,
        "num_items": num_items,
        "capacity": capacity,
        "results": results,
        "total_time_ms": total_time
    }


def save_all_instances():
    """Save all knapsack instances to files"""
    print_header("Saving Knapsack Instances", 50)
    sizes = ["small", "medium", "large", "xlarge"]
    for size in sizes:
        items, capacity = get_problem_instance(size, auto_save=True)
        print(f"✓ Saved {size} instance ({len(items)} items, capacity {capacity})")


def main():
    parser = argparse.ArgumentParser(description='Optimization Algorithms Project')
    parser.add_argument('--problem', type=str, choices=['tsp', 'knapsack', 'both'], 
                        default='both', help='Problem to solve')
    parser.add_argument('--tsp-instance', type=str, default='berlin52',
                        choices=['berlin52', 'kroA100', 'kroB100', 'random50', 'random100', 'random200'],
                        help='TSP instance to use')
    parser.add_argument('--knapsack-size', type=str, default='small',
                        choices=['small', 'medium', 'large', 'xlarge'],
                        help='Knapsack instance size')
    parser.add_argument('--no-auto-save', action='store_true',
                        help='Disable auto-saving of knapsack instances')
    parser.add_argument('--generate-only', action='store_true',
                        help='Only generate data files without running algorithms')
    parser.add_argument('--no-save-results', action='store_true',
                        help='Do not save results to files')
    parser.add_argument('--save-instances', action='store_true',
                        help='Save knapsack instances to files')
    
    args = parser.parse_args()
    
    print("\n" + "=" * 70)
    print("  OPTIMIZATION ALGORITHMS PROJECT")
    print("  Auto-generating all data files from code")
    print("=" * 70)
    
    # Setup directories
    setup_directories()
    
    # Auto-generate all data (unless disabled)
    if not args.no_auto_save:
        auto_generate_all_data()
    
    if args.save_instances:
        save_all_instances()
    
    if args.generate_only:
        print("\n✅ Data generation complete! Files saved to data/ directory.")
        return
    
    all_results = {}
    save_results = not args.no_save_results
    
    if args.problem in ['tsp', 'both']:
        result = run_tsp(args.tsp_instance, save=save_results)
        if result:
            all_results['tsp'] = [result]
    
    if args.problem in ['knapsack', 'both']:
        result = run_knapsack(args.knapsack_size, save=save_results)
        if result:
            all_results['knapsack'] = [result]
    
    # Save summary report
    if save_results and all_results:
        summary_file = save_summary_report(all_results)
        print(f"\n📊 Summary report saved to: {summary_file}")
    
    print("\n" + "=" * 70)
    print("  Execution Complete!")
    print(f"  Results saved to: results/ folder")
    print("=" * 70)


if __name__ == "__main__":
    main()