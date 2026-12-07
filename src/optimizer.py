import math
import random
from allocation_algorithm import (FREQUENCIES, count_frequency_conflicts)

"""Improve a frequency allocation using Simulated Annealing.
Returns:
        best_allocation: Best allocation discovered.
        best_score: Number of conflicts in that allocation.
        history: Best score after each iteration."""

def simulated_annealing(graph,initial_allocation,frequencies=FREQUENCIES,initial_temperature=2.0,cooling_rate=0.995,iterations=20000,seed=42):
    if not frequencies:
        raise ValueError("At least one frequency is required.")

    if initial_temperature <= 0:
        raise ValueError("Initial temperature must be positive.")

    if not 0 < cooling_rate < 1:
        raise ValueError("Cooling rate must be between 0 and 1.")

    if iterations <= 0:
        raise ValueError("Iterations must be positive.")

    if set(initial_allocation) != set(graph.nodes()):
        raise ValueError("Initial allocation must contain every graph node.")

    if not set(initial_allocation.values()).issubset(frequencies):
        raise ValueError("Initial allocation contains an unavailable frequency.")

    rng = random.Random(seed)
    #Start with the DSATUR allocation.
    current_allocation = initial_allocation.copy()
    current_score = len(count_frequency_conflicts(graph,current_allocation))

    # Record the best solution discovered.
    best_allocation = current_allocation.copy()
    best_score = current_score

    temperature = initial_temperature
    history = [best_score]
    nodes = list(graph.nodes())
    for iteration in range(iterations):
        # Stop if there is no meaningful temperature left.
        if temperature < 0.001:
            break

        # Generate a neighbouring allocation.
        candidate_allocation = current_allocation.copy()
        selected_node = rng.choice(nodes)
        alternative_frequencies = [frequency for frequency in frequencies if frequency != current_allocation[selected_node]]
        new_frequency = rng.choice(alternative_frequencies)
        candidate_allocation[selected_node] = new_frequency

        # Evaluate the candidate allocation.
        candidate_score = len(count_frequency_conflicts(graph,candidate_allocation))
        score_difference = candidate_score - current_score

        # Decide whether to accept the candidate.
        if score_difference <= 0:
            accept = True
        else:
            acceptance_probability = math.exp(-score_difference / temperature)
            accept = rng.random() < acceptance_probability

        if accept:
            current_allocation = candidate_allocation
            current_score = candidate_score

        # Update the best solution.
        if current_score < best_score:
            best_allocation = current_allocation.copy()
            best_score = current_score

        history.append(best_score)
        temperature *= cooling_rate

    return best_allocation, best_score, history  # Gradually reduce the temperature.

"""    Run Simulated Annealing multiple times
    and retain the best allocation"""
def multi_start_optimisation(graph,initial_allocation,frequencies=FREQUENCIES,number_of_runs=10):
    best_allocation = initial_allocation.copy()
    best_score = len(count_frequency_conflicts(graph,best_allocation))

    run_results = []

    for run in range(number_of_runs):
        candidate, score, history = simulated_annealing(graph,initial_allocation,frequencies=frequencies,initial_temperature=5.0,cooling_rate=0.9995,iterations=20000,seed=42 + run)
        run_results.append({
            "Run": run + 1,
            "Initial_Score": len(count_frequency_conflicts(graph,initial_allocation)),
            "Best_Score": score,
            "Iterations_Executed": len(history) - 1
        })

        if score < best_score:
            best_score = score
            best_allocation = candidate.copy()

    return best_allocation, best_score, run_results
