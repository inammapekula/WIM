
import os
import matplotlib.pyplot as plt


def plot_frequency_allocation(graph, allocation):
    """
    Visualise cellular sites, allocated frequencies,
    and interference relationships.

    Parameters:
        graph: NetworkX interference graph.
        allocation: Dictionary mapping Cell IDs to frequencies.

    Returns:
        Path to the saved visualisation.
    """

    # Define a colour for each available frequency
    frequency_colours = {
        110: "red",
        111: "blue",
        112: "green",
        113: "orange",
        114: "purple",
        115: "brown"
    }

    # Validate allocation
    if not isinstance(allocation, dict):
        raise TypeError("Allocation must be a dictionary.")

    if set(graph.nodes) != set(allocation.keys()):
        raise ValueError(
            "Allocation must contain exactly the sites in the graph."
        )

    invalid_frequencies = set(allocation.values()) - set(frequency_colours)

    if invalid_frequencies:
        raise ValueError(
            f"Unsupported frequencies found: {invalid_frequencies}"
        )

    # Create output directory if it does not exist
    output_directory = os.path.join("outputs")
    os.makedirs(output_directory, exist_ok=True)

    output_path = os.path.join(
        output_directory,
        "frequency_allocation.png"
    )

    # Create figure
    fig, ax = plt.subplots(figsize=(12, 9))

    # Draw interference relationships
    for cell_a, cell_b in graph.edges():

        x1 = graph.nodes[cell_a]["Easting"]
        y1 = graph.nodes[cell_a]["Northing"]

        x2 = graph.nodes[cell_b]["Easting"]
        y2 = graph.nodes[cell_b]["Northing"]

        # Highlight actual same-frequency conflicts
        if allocation[cell_a] == allocation[cell_b]:
            line_colour = "red"
            line_width = 1.8
            line_alpha = 0.85
        else:
            line_colour = "grey"
            line_width = 0.7
            line_alpha = 0.3

        ax.plot(
            [x1, x2],
            [y1, y2],
            color=line_colour,
            linewidth=line_width,
            alpha=line_alpha,
            zorder=1
        )

    # Plot cellular sites
    for cell, frequency in allocation.items():

        x = graph.nodes[cell]["Easting"]
        y = graph.nodes[cell]["Northing"]

        ax.scatter(
            x,
            y,
            color=frequency_colours[frequency],
            s=110,
            edgecolors="black",
            linewidths=0.8,
            zorder=2
        )

        # Annotate each site with its Cell ID
        ax.annotate(
            cell,
            (x, y),
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=9,
            fontweight="bold"
        )

    # Create frequency legend
    legend_handles = []

    for frequency, colour in frequency_colours.items():

        handle = plt.Line2D(
            [0],
            [0],
            marker="o",
            color="white",
            markerfacecolor=colour,
            markeredgecolor="black",
            markersize=9,
            label=f"Frequency {frequency}"
        )

        legend_handles.append(handle)

    # Add interference relationship legend
    legend_handles.extend([
        plt.Line2D(
            [0], [0],
            color="grey",
            linewidth=1,
            label="Interference relationship"
        ),
        plt.Line2D(
            [0], [0],
            color="red",
            linewidth=2,
            label="Same-frequency conflict"
        )
    ])

    ax.legend(
        handles=legend_handles,
        title="Legend",
        loc="best"
    )

    # Add plot labels and formatting
    ax.set_title(
        "Cellular Frequency Allocation and Interference Relationships",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel("Easting (metres)")
    ax.set_ylabel("Northing (metres)")

    ax.grid(
        True,
        linestyle="--",
        alpha=0.4
    )

    # Maintain equal geographical scale
    ax.set_aspect("equal", adjustable="datalim")

    fig.tight_layout()

    # Save visualisation
    fig.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    print(f"\nVisualisation saved successfully: {output_path}")

    return output_path

