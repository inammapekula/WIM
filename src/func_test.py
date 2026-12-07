from dataloader import load_cells
from calculate_distance import calculate_all_distances
from threshold_analytics import analyse_distances
cells = load_cells("data/cells.csv")

distances = calculate_all_distances(cells)

print("Number of cellular sites:", len(cells))
print("Number of calculated distances:", len(distances))

print("\nClosest pair:")
print(distances.loc[distances["Distance"].idxmin()])

print("\nFarthest pair:")
print(distances.loc[distances["Distance"].idxmax()])

print("\nDescriptive statistics:")
print(distances["Distance"].describe())

# Perform statistical threshold analysis.
summary, comparison = analyse_distances(distances)

print("\nSTATISTICAL SUMMARY")

for statistic, value in summary.items():
    print(f"{statistic}: {value}")

print("\nTHRESHOLD COMPARISON")

print(
    comparison.round(2).to_string(index=False)
)

#interference

from dataloader import load_cells
from calculate_distance import calculate_all_distances
from threshold_analytics import analyse_distances
from interference_model import (
    build_interference_graph,
    get_graph_summary
)


# Load data.
cells = load_cells("data/cells.csv")

# Calculate pairwise distances.
distances = calculate_all_distances(cells)

# Analyse candidate thresholds.
summary, comparison = analyse_distances(distances)

# Test using the median threshold.
threshold = summary["Median"]

# Construct interference graph.
graph = build_interference_graph(
    cells,
    distances,
    threshold
)

# Display graph information.
print("\nSELECTED THRESHOLD:", threshold)

print("\nGRAPH SUMMARY:")

for key, value in get_graph_summary(graph).items():
    print(f"{key}: {value}")

print("\nINTERFERENCE RELATIONSHIPS:")

for cell_a, cell_b, attributes in graph.edges(data=True):
    print(
        f"{cell_a} -- {cell_b}: "
        f"{attributes['distance']:.2f} metres"
    )

#allocation

from allocation_algorithm import (
    dsatur_allocation,
    count_frequency_conflicts
)


# Generate baseline allocation.
allocation = dsatur_allocation(graph)

# Count frequency conflicts.
conflicts = count_frequency_conflicts(
    graph,
    allocation
)

print("\nDSATUR FREQUENCY ALLOCATION")

for cell_id in sorted(allocation):
    print(f"Cell {cell_id}: Frequency {allocation[cell_id]}")

print("\nBASELINE EVALUATION")

print("Sites allocated:", len(allocation))
print("Frequencies used:", sorted(set(allocation.values())))
print("Frequency conflicts:", len(conflicts))

print("\nCONFLICTING PAIRS")

for cell_a, cell_b in conflicts:
    print(
        f"{cell_a} -- {cell_b}: "
        f"Frequency {allocation[cell_a]}"
    )

#optimizer

from optimizer import simulated_annealing
import pandas as pd

# Run Simulated Annealing.
optimised_allocation, optimised_score, history = (
    simulated_annealing(
        graph,
        allocation
    )
)

# Evaluate the optimised allocation.
optimised_conflicts = count_frequency_conflicts(
    graph,
    optimised_allocation
)

print("\nSIMULATED ANNEALING ALLOCATION")

for cell_id in sorted(optimised_allocation):
    print(
        f"Cell {cell_id}: "
        f"Frequency {optimised_allocation[cell_id]}"
    )

print("\nOPTIMISATION RESULTS")

print("Initial conflicts:", len(conflicts))
print("Optimised conflicts:", optimised_score)

print(
    "Improvement:",
    len(conflicts) - optimised_score
)

print(
    "Optimised frequencies used:",
    sorted(set(optimised_allocation.values()))
)

print("\nOPTIMISED CONFLICTING PAIRS")

for cell_a, cell_b in optimised_conflicts:
    print(
        f"{cell_a} -- {cell_b}: "
        f"Frequency {optimised_allocation[cell_a]}"
    )

#multi simulation
from optimizer import multi_start_optimisation
best_allocation, best_score, run_results = (
    multi_start_optimisation(
        graph,
        allocation
    )
)

print("\nMULTI-START OPTIMISATION RESULTS")

print(
    pd.DataFrame(run_results).to_string(index=False)
)

print("\nBEST ALLOCATION")

for cell_id in sorted(best_allocation):
    print(
        f"Cell {cell_id}: Frequency "
        f"{best_allocation[cell_id]}"
    )

print("\nFINAL EVALUATION")

print("DSATUR conflicts:", len(conflicts))
print("Best optimised conflicts:", best_score)

print(
    "Improvement:",
    len(conflicts) - best_score
)

print("\nREMAINING CONFLICTS")

for cell_a, cell_b in count_frequency_conflicts(
    graph,
    best_allocation
):
    print(
        f"{cell_a} -- {cell_b}: "
        f"Frequency {best_allocation[cell_a]}"
    )



from evaluation import evaluate_allocation, compare_allocations
from allocation_algorithm import dsatur_allocation, FREQUENCIES

# Generate the DSATUR allocation dictionary
dsatur_result = dsatur_allocation(graph, FREQUENCIES)

# Generate the optimised allocation
best_allocation, best_score, run_results = multi_start_optimisation(
    graph,
    dsatur_result,
    FREQUENCIES
)

# Evaluate both allocations
dsatur_results = evaluate_allocation(
    graph,
    dsatur_result,
    FREQUENCIES
)

optimised_results = evaluate_allocation(
    graph,
    best_allocation,
    FREQUENCIES
)

# Compare the two algorithms
comparison = compare_allocations(
    dsatur_results,
    optimised_results
)

print("\nDSATUR EVALUATION")
print(dsatur_results)

print("\nOPTIMISED EVALUATION")
print(optimised_results)

print("\nALGORITHM COMPARISON")
print(comparison)

# Visualisation
from visualization import plot_frequency_allocation

plot_frequency_allocation(
    graph,
    best_allocation
)