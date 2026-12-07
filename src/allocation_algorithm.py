"""Allocate frequencies using the DSATUR heuristic.

    Selection priority:
    1. Highest saturation degree.
    2. Highest graph degree when saturation is tied.
    3. Cell ID as a deterministic tie-breaker.

    Assign the lowest available frequency.
    If none is available, choose the frequency
    causing the fewest immediate conflicts."""

FREQUENCIES = [110, 111, 112, 113, 114, 115]
def dsatur_allocation(graph, frequencies=FREQUENCIES):
    if not frequencies:
        raise ValueError("At least one frequency is required.")

    allocation = {}
    unallocated = set(graph.nodes())
    while unallocated:
        #Select the vertex with the highest saturation degree.
        selected_node = min(
            unallocated,
            key=lambda node: (-len({allocation[neighbour]
                    for neighbour in graph.neighbors(node)
                    if neighbour in allocation}),-graph.degree(node),str(node)))

        #Find frequencies already used by allocated neighbours.
        neighbour_frequencies = {allocation[neighbour] for neighbour in graph.neighbors(selected_node) if neighbour in allocation}

        #Find frequencies not used by neighbouring sites.
        available_frequencies = [frequency for frequency in frequencies if frequency not in neighbour_frequencies]

        if available_frequencies:
            selected_frequency = min(available_frequencies)#Use the lowest available frequency.

        else:
            #No conflict free frequency is available, then choose the frequency causing the fewest conflicts.
            conflict_counts = {frequency: sum(allocation[neighbour] == frequency
                    for neighbour in graph.neighbors(selected_node)
                    if neighbour in allocation
                )
                for frequency in frequencies
            }

            selected_frequency = min(frequencies,key=lambda frequency: (conflict_counts[frequency],frequency))

        allocation[selected_node] = selected_frequency
        unallocated.remove(selected_node)
    return allocation


def count_frequency_conflicts(graph, allocation):
    #Count edges whose endpoints share the same frequency.
    conflicts = []
    for cell_a, cell_b in graph.edges():
        if allocation[cell_a] == allocation[cell_b]:
            conflicts.append((cell_a, cell_b))

    return conflicts
