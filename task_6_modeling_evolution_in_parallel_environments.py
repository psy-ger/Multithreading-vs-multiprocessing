"""
Task 6: Simple evolutionary simulation with parallel organism evaluation.

Each organism has an energy and a genome (single float). Each generation:
 - organisms consume or gain energy depending on genome
 - fitness is computed from energy and genome
 - top fraction survives and reproduces with mutation

Evaluation is done in parallel per generation using threads or processes.
"""

from __future__ import annotations

import argparse
import random
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from typing import List, Dict


def evaluate_organism(org: Dict) -> Dict:
    """Evaluate a single organism's energy and fitness.

    Parameters:
        org: Dictionary with keys 'energy' (float) and 'genome' (float 0..1).

    Returns:
        A new organism dict with updated 'energy' and computed 'fitness'.
    """

    genome = org["genome"]
    # random environment factor
    env = random.uniform(0.8, 1.2)
    gain = env * (0.5 + genome) - (0.2 * genome)
    org = org.copy()
    org["energy"] += gain
    # fitness: energy * genome (example)
    org["fitness"] = org["energy"] * (0.5 + genome)
    return org


def reproduce(parent: Dict, mutation_rate: float) -> Dict:
    """Produce a child organism from a parent with optional mutation.

    Parameters:
        parent: Parent organism dict with 'energy' and 'genome'.
        mutation_rate: Probability to mutate the child's genome.

    Returns:
        Child organism dict with half of parent's energy and possibly mutated genome.
    """

    child = {"energy": parent["energy"] * 0.5, "genome": parent["genome"]}
    # mutate genome
    if random.random() < mutation_rate:
        child["genome"] = min(
            1.0, max(0.0, child["genome"] + random.uniform(-0.1, 0.1)))
    return child


def simulate(pop_size: int = 100, generations: int = 20, mode: str = "thread", workers: int = 4, sel_rate: float = 0.5, mutation_rate: float = 0.1):
    """Run the evolutionary simulation for a number of generations.

    Parameters:
        pop_size: Number of organisms in population.
        generations: Number of generations to simulate.
        mode: 'thread' or 'process' for parallel evaluation.
        workers: Number of parallel workers.
        sel_rate: Fraction of population that survives each generation.
        mutation_rate: Probability of mutating genome during reproduction.

    Returns:
        Final population list of organism dicts.
    """

    # initial population
    pop: List[Dict] = [{"energy": random.uniform(
        0.0, 1.0), "genome": random.random(), "fitness": 0.0} for _ in range(pop_size)]

    Executor = ProcessPoolExecutor if mode == "process" else ThreadPoolExecutor

    for gen in range(1, generations + 1):
        # evaluate in parallel
        with Executor(max_workers=workers) as ex:
            futures = [ex.submit(evaluate_organism, org) for org in pop]
            new_pop = [f.result() for f in as_completed(futures)]

        # sort by fitness
        new_pop.sort(key=lambda o: o["fitness"], reverse=True)
        survivors = new_pop[: max(1, int(len(new_pop) * sel_rate))]

        # reproduce to refill population
        children = []
        while len(survivors) + len(children) < pop_size:
            parent = random.choice(survivors)
            child = reproduce(parent, mutation_rate)
            children.append(child)

        pop = survivors + children

        # reporting
        avg_energy = sum(o["energy"] for o in pop) / len(pop)
        avg_genome = sum(o["genome"] for o in pop) / len(pop)
        best = pop[0]
        print(
            f"Gen {gen:02d}: best_fitness={best['fitness']:.3f}, avg_energy={avg_energy:.3f}, avg_genome={avg_genome:.3f}")

    return pop


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Parallel evolutionary simulation (task 6)")
    p.add_argument("--pop", type=int, default=100, help="Population size")
    p.add_argument("--gens", type=int, default=20, help="Generations")
    p.add_argument("--mode", choices=["thread", "process"], default="thread")
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--sel-rate", type=float, default=0.5)
    p.add_argument("--mut-rate", type=float, default=0.1)
    args = p.parse_args(argv)

    simulate(pop_size=args.pop, generations=args.gens, mode=args.mode,
             workers=args.workers, sel_rate=args.sel_rate, mutation_rate=args.mut_rate)


if __name__ == "__main__":
    main()
