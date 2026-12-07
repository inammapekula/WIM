import pandas as pd
import argparse
from pathlib import Path
from dataloader import load_cells
from calculate_distance import calculate_all_distances
from threshold_analytics import analyse_distances
from interference_model import build_interference_graph, get_graph_summary
from allocation_algorithm import (dsatur_allocation,count_frequency_conflicts,FREQUENCIES)
from optimizer import multi_start_optimisation
from evaluation import evaluate_allocation, compare_allocations
from visualization import plot_frequency_allocation
from evaluation import ( evaluate_allocation, compare_allocations,export_allocation)

#Parse command-line arguments.
def parse_arguments():
    parser = argparse.ArgumentParser(description="Cellular Frequency Allocation System")
    parser.add_argument("--input",type=str,default="../data/cells.csv",help="Path to the cellular sites CSV file")
    return parser.parse_args()

#Coordinate the complete cellular frequency allocation process
def main():
    print("\n========================================")
    print("   CELLULAR FREQUENCY ALLOCATION SYSTEM")
    print("========================================")
    project_directory = Path(__file__).resolve().parent.parent
    args = parse_arguments()
    cells = load_cells(args.input)
    print("\nDATA LOADING")
    print("Number of cellular sites:", len(cells))
     
    #pairwise distance calculation
    distances = calculate_all_distances(cells)
    print("\nDISTANCE ANALYSIS")
    print("Number of calculated distances:", len(distances))
    print("\nClosest pair:")
    print(distances.loc[distances["Distance"].idxmin()])
    print("\nFarthest pair:")
    print(distances.loc[distances["Distance"].idxmax()])

    #ANALYSE PROXIMITY THRESHOLDS
    summary, threshold_comparison = analyse_distances(distances)
    print("\nSTATISTICAL SUMMARY")
    for statistic, value in summary.items():
        print(f"{statistic}: {value}")

    print("\nTHRESHOLD COMPARISON")
    print(threshold_comparison.round(2).to_string(index=False))

    # Select median as the proximity threshold
    threshold = summary["Median"]
    print("\nSELECTED PROXIMITY THRESHOLD:")
    print(f"{threshold:.2f} metres")

    
    #CONSTRUCT INTERFERENCE GRAPH
    graph = build_interference_graph(cells,distances,threshold)
    graph_summary = get_graph_summary(graph)
    print("\nINTERFERENCE GRAPH SUMMARY")
    for key, value in graph_summary.items():
        print(f"{key}: {value}")

    print("\nINTERFERENCE RELATIONSHIPS")
    for cell_a, cell_b, attributes in graph.edges(data=True):
        print(f"{cell_a} -- {cell_b}: "f"{attributes['distance']:.2f} metres")

    #GENERATE BASELINE DSATUR ALLOCATION
    allocation = dsatur_allocation(graph,FREQUENCIES)
    conflicts = count_frequency_conflicts(graph,allocation)
    print("\nDSATUR FREQUENCY ALLOCATION")
    for cell_id in sorted(allocation):
        print(f"Cell {cell_id}: "f"Frequency {allocation[cell_id]}")

    print("\nDSATUR RESULTS")
    print("Sites allocated:", len(allocation))
    print("Frequencies used:", sorted(set(allocation.values())))
    print("Frequency conflicts:", len(conflicts))

    #OPTIMISE USING MULTI-START SIMULATED ANNEALING
    print("\nRUNNING MULTI-START OPTIMISATION...")
    best_allocation, best_score, run_results = (multi_start_optimisation(graph,allocation,FREQUENCIES))
    print("\nMULTI-START OPTIMISATION RESULTS")
    print(pd.DataFrame(run_results).to_string(index=False))
    print("\nBEST FREQUENCY ALLOCATION")

    for cell_id in sorted(best_allocation):
        print(f"Cell {cell_id}: "f"Frequency {best_allocation[cell_id]}")
    export_allocation(best_allocation)
    
    #EVALUATE BOTH ALLOCATIONS
    dsatur_results = evaluate_allocation(graph,allocation,FREQUENCIES)
    optimised_results = evaluate_allocation(graph,best_allocation,FREQUENCIES)
    comparison = compare_allocations(dsatur_results,optimised_results)
    print("\nDSATUR EVALUATION")
    for key, value in dsatur_results.items():
        print(f"{key}: {value}")

    print("\nOPTIMISED EVALUATION")
    for key, value in optimised_results.items():
        print(f"{key}: {value}")

    print("\nALGORITHM COMPARISON")
    for key, value in comparison.items():
        print(f"{key}: {value}")

    #DISPLAY REMAINING CONFLICTS
    remaining_conflicts = count_frequency_conflicts(graph,best_allocation)
    print("\nREMAINING FREQUENCY CONFLICTS")
    if remaining_conflicts:
        for cell_a, cell_b in remaining_conflicts:
            print(f"{cell_a} -- {cell_b}: "f"Frequency {best_allocation[cell_a]}")
    else:
        print("No frequency conflicts detected.")

    #GENERATE VISUALISATION
    print("\nGENERATING FREQUENCY ALLOCATION VISUALISATION...")
    plot_frequency_allocation(graph,best_allocation)
    print("\n========================================")
    print("       APPLICATION COMPLETED")
    print("========================================")


if __name__ == "__main__":
    main()


