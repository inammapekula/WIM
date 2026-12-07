import numpy as np
import pandas as pd

#Analyse pairwise cellular site distances and generate candidate proximity thresholds.
def analyse_distances(distances):
    if "Distance" not in distances.columns:
        raise ValueError("Distance DataFrame must contain a Distance column.")
    values = distances["Distance"].dropna().to_numpy()

    if len(values) == 0:
        raise ValueError("No valid distances available.")

    #descriptive statistics.
    minimum = np.min(values)
    maximum = np.max(values)
    mean = np.mean(values)
    median = np.median(values)
    q1 = np.percentile(values, 25)
    q3 = np.percentile(values, 75)

    #Calculate grouped mode using the Freedman-Diaconis rule.
    iqr = q3 - q1
    if iqr > 0:
        bin_width = 2 * iqr / (len(values) ** (1 / 3))
        number_of_bins = int(np.ceil((maximum - minimum) / bin_width))
    else:
        number_of_bins = int(np.sqrt(len(values)))

    number_of_bins = max(1, number_of_bins)
    frequencies, bin_edges = np.histogram(values, bins=number_of_bins)
    modal_bin = np.argmax(frequencies)
    modal_lower = bin_edges[modal_bin]
    modal_upper = bin_edges[modal_bin + 1]

    mode = (modal_lower + modal_upper) / 2

    #Store the candidate thresholds.
    thresholds = {"Minimum": minimum,"Q1": q1,"Median": median,"Mean": mean,"Mode": mode,"Q3": q3,"Maximum": maximum}
    #Count relationships for every threshold.
    comparison = []
    for name, threshold in thresholds.items():
        number_of_pairs = int(np.sum(values <= threshold))
        percentage = (number_of_pairs / len(values)) * 100
        comparison.append({"Statistic": name,"Threshold_m": threshold,"Interference_Pairs": number_of_pairs,"Percentage_of_Pairs": percentage})

    comparison_df = pd.DataFrame(comparison)

    #Return the statistical summary.
    summary = {"Number_of_Distances": len(values),"Minimum": minimum,"Maximum": maximum,"Mean": mean,
        "Median": median,
        "Q1": q1,
        "Q3": q3,
        "IQR": iqr,
        "Mode": mode,
        "Modal_Int": (modal_lower, modal_upper),
        "Modal_Freq": int(frequencies[modal_bin]),
        "Num_of_Bins": number_of_bins}

    return summary, comparison_df
