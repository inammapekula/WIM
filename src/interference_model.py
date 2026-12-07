import networkx as nx

#Construct an interference graph using a proximity threshold, nodes represent cellular sites and edges represent geographical interference relationships.

import networkx as nx


def build_interference_graph(cells, distances, threshold):
    """
    Build an interference graph using a distance threshold.

    Nodes represent cellular sites.
    Edges represent geographically close sites.
    """

    graph = nx.Graph()

    # Add cellular sites and their geographical coordinates
    for _, row in cells.iterrows():

        graph.add_node(
            row["Cell_ID"],
            Easting=float(row["Easting"]),
            Northing=float(row["Northing"]),
            Latitude=float(row["Latitude"]),
            Longitude=float(row["Longitude"])
        )

    # Add interference relationships
    for _, row in distances.iterrows():

        if row["Distance"] <= threshold:

            graph.add_edge(
                row["Cell_A"],
                row["Cell_B"],
                distance=float(row["Distance"])
            )

    return graph


def get_graph_summary(graph):
    """
    Return basic statistics about the interference graph.
    """

    return {
        "Nodes": graph.number_of_nodes(),
        "Edges": graph.number_of_edges(),
        "Average_Degree": (
            sum(dict(graph.degree()).values()) / graph.number_of_nodes()
            if graph.number_of_nodes() > 0 else 0
        )
    }
