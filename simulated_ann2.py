#!/usr/bin/env python3
"""simulated_ann2 - Simulated annealing optimization."""
import sys, random, math
def optimize(cost_fn, neighbor_fn, initial, temp=1000, cooling=0.995, min_temp=1e-8, max_iter=100000):
    current = initial; best = current; current_cost = cost_fn(current); best_cost = current_cost
    t = temp
    for i in range(max_iter):
        if t < min_temp: break
        candidate = neighbor_fn(current); cand_cost = cost_fn(candidate)
        delta = cand_cost - current_cost
        if delta < 0 or random.random() < math.exp(-delta / t):
            current = candidate; current_cost = cand_cost
        if current_cost < best_cost: best = current; best_cost = current_cost
        t *= cooling
    return best, best_cost
def tsp_demo(n=10):
    cities = [(random.uniform(0,100), random.uniform(0,100)) for _ in range(n)]
    def dist(tour):
        return sum(math.hypot(cities[tour[i]][0]-cities[tour[(i+1)%n]][0], cities[tour[i]][1]-cities[tour[(i+1)%n]][1]) for i in range(n))
    def neighbor(tour):
        t = list(tour); i, j = sorted(random.sample(range(n), 2)); t[i:j+1] = reversed(t[i:j+1]); return t
    initial = list(range(n))
    best, cost = optimize(dist, neighbor, initial)
    print(f"TSP with {n} cities: best distance = {cost:.2f}")
    print(f"Tour: {best}")
if __name__=="__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    tsp_demo(n)
