import numpy as np
import pandas as pd

    #Calculate Euclidean distance between two sites.
def calculate_distance(cell_a, cell_b):
    easting_difference = (cell_a["Easting"] - cell_b["Easting"])
    northing_difference = (cell_a["Northing"] - cell_b["Northing"])
    distance = np.sqrt(easting_difference ** 2 + northing_difference ** 2)
    return distance

#Calculate distances between every unique pair of sites.
def calculate_all_distances(cells):
    distances = []
    for i in range(len(cells)):
        for j in range(i + 1, len(cells)):
            cell_a = cells.iloc[i]
            cell_b = cells.iloc[j]
            distance = calculate_distance(cell_a, cell_b)
            distances.append({"Cell_A": cell_a["Cell_ID"],"Cell_B": cell_b["Cell_ID"],"Distance": distance})
    return pd.DataFrame(distances)
