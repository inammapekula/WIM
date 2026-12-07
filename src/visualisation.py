
import matplotlib.pyplot as plt


def plot_frequency_allocation(graph, allocation):
    """
    Visualise cellular sites, allocated frequencies,
    and interference relationships.
    """

    # Assign a distinct colour to each frequency
    frequency_colours = {
        110: "red",
        111: "blue",
        112: "green",
        113: "orange",
        114: "purple",
        115: "brown"
    }

    # Create the plot
    plt.figure(figsize=(12, 9))

    # Draw interference relationships
    for cell_a, cell_b in graph.edges():

        x1 = graph.nodes[cell_a]["Easting"]
        y1 = graph.nodes[cell_a]["Northing"]

        x2 = graph.nodes[cell_b]["Easting"]
        y2 = graph.nodes[cell_b]["Northing"]

        plt.plot(
            [x1, x2],
            [y1, y2],
            color="grey",
            alpha=0.35,
            linewidth=0.8,
            zorder=1
        )

    # Plot each cellular site
    for cell, frequency in allocation.items():

        x = graph.nodes[cell]["Easting"]
        y = graph.nodes[cell]["Northing"]

        plt.scatter(
            x,
            y,
            color=frequency_colours[frequency],
            s=100,
            edgecolors="black",
            zorder=2,
            label=f"Frequency {frequency}"
        )

        # Display the cell ID
        plt.annotate(
            cell,
            (x, y),
            xytext=(5, 5),
            textcoords="offset points",
            fontsize=9
        )

    # Create a unique legend
    handles = []
    labels = []

    for frequency, colour in frequency_colours.items():

        handle = plt.Line2D(
            [0],
            [0],
            marker="o",
            color="w",
            markerfacecolor=colour,
            markeredgecolor="black",
            markersize=9
        )

        handles.append(handle)
        labels.append(f"Frequency {frequency}")

    plt.legend(handles, labels, title="Allocated Frequencies")

    # Add plot details
    plt.title("Cellular Frequency Allocation and Interference Relationships")
    plt.xlabel("Easting (metres)")
    plt.ylabel("Northing (metres)")

    plt.grid(True, linestyle="--", alpha=0.4)
    plt.axis("equal")

    plt.tight_layout()

    # Save and display the visualisation
    plt.savefig(
        "outputs/frequency_allocation.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
