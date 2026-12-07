from collections import Counter
from allocation_algorithm import count_frequency_conflicts

"""Evaluate a frequency allocation using conflict and
    frequency utilisation metrics.

    Parameters:
        graph: NetworkX interference graph.
        allocation: Dictionary mapping Cell IDs to frequencies.
        frequencies: List of available frequencies.

    Returns:
        Dictionary containing allocation performance metrics."""

def evaluate_allocation(graph, allocation, frequencies):
    # Validate that an allocation dictionary was provided
    if not isinstance(allocation, dict):
        raise TypeError(
            "Allocation must be a dictionary of Cell IDs and frequencies."
        )

    # Ensure every site in the graph has been allocated
    graph_cells = set(graph.nodes)
    allocated_cells = set(allocation.keys())

    if graph_cells != allocated_cells:
        raise ValueError(
            "Allocation does not match the sites in the interference graph."
        )

    # Ensure only permitted frequencies are assigned
    if not set(allocation.values()).issubset(set(frequencies)):
        raise ValueError(
            "Allocation contains frequencies outside the permitted frequency set."
        )

    # Count frequency conflicts
    conflicts = count_frequency_conflicts(graph, allocation)
    total_conflicts = len(conflicts)

    # Calculate total interference relationships
    total_relationships = graph.number_of_edges()

    # Calculate conflict-free relationships
    conflict_free = total_relationships - total_conflicts

    # Calculate percentage of conflict-free relationships
    if total_relationships > 0:
        conflict_free_percentage = (
            conflict_free / total_relationships
        ) * 100
    else:
        conflict_free_percentage = 100.0

    # Calculate frequency utilisation
    frequency_counts = Counter(allocation.values())

    frequency_utilisation = {
        frequency: frequency_counts.get(frequency, 0)
        for frequency in frequencies
    }

    # Return evaluation results
    return {
        "Total_Sites": graph.number_of_nodes(),
        "Total_Interference_Relationships": total_relationships,
        "Total_Conflicts": total_conflicts,
        "Conflict_Free_Relationships": conflict_free,
        "Conflict_Free_Percentage": round(
            conflict_free_percentage, 2
        ),
        "Frequency_Utilisation": frequency_utilisation,
        "Conflicts": conflicts
    }


def compare_allocations(dsatur_results, optimised_results):
    """
    Compare the DSATUR allocation with the optimised allocation.
    """

    dsatur_conflicts = dsatur_results["Total_Conflicts"]
    optimised_conflicts = optimised_results["Total_Conflicts"]

    improvement = dsatur_conflicts - optimised_conflicts

    if dsatur_conflicts > 0:
        improvement_percentage = (
            improvement / dsatur_conflicts
        ) * 100
    else:
        improvement_percentage = 0.0

    return {
        "DSATUR_Conflicts": dsatur_conflicts,
        "Optimised_Conflicts": optimised_conflicts,
        "Conflict_Improvement": improvement,
        "Improvement_Percentage": round(improvement_percentage, 2)
    }


import os
import pandas as pd


def export_allocation(allocation, output_directory="outputs"):
    """Export cellular site frequency allocations to CSV."""

    os.makedirs(output_directory, exist_ok=True)

    allocation_df = pd.DataFrame(
        list(allocation.items()),
        columns=["Cell_ID", "Frequency"]
    )

    output_path = os.path.join(
        output_directory,
        "frequency_allocation.csv"
    )

    allocation_df.to_csv(output_path, index=False)

    print(f"\nAllocation exported successfully: {output_path}")

    return allocation_df
