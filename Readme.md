# Cellular Frequency Allocation System

## 1. Project Overview

The Cellular Frequency Allocation System is a Python-based command-line application that assigns available frequencies to cellular network sites while minimising frequency interference between geographically close sites.

The application uses geographical coordinates to calculate distances between cellular sites and constructs an interference graph to represent proximity relationships. It then applies graph-colouring techniques and heuristic optimisation to determine frequency allocations.

The system is designed to be generic: different cellular site datasets can be supplied without modifying the underlying allocation algorithms.

## 2. Problem Statement

Cellular networks require frequencies to be allocated to different sites. When geographically close sites use the same frequency, they may experience co-channel interference.

The objective is to allocate frequencies from the available set:

`110, 111, 112, 113, 114, 115`

while minimising the number of interference relationships in which two connected sites share the same frequency.

Frequency reuse is permitted between sites that are not considered neighbours under the selected proximity threshold.

## 3. Methodology

The application follows these main stages:

1. **Data loading:** Reads cellular site information from a CSV file and validates the required columns and data.
2. **Distance calculation:** Calculates Euclidean distances between every unique pair of cellular sites using their Easting and Northing coordinates.
3. **Threshold analysis:** Calculates descriptive statistics, including the minimum, maximum, mean, median, quartiles and mode of the pairwise distances.
4. **Interference modelling:** Uses the selected proximity threshold to construct an undirected graph. Each cellular site represents a vertex, while an edge represents a pair of sites within the threshold.
5. **Initial allocation:** Applies the DSATUR graph-colouring heuristic to allocate frequencies while prioritising highly constrained sites.
6. **Optimisation:** Applies Simulated Annealing through multiple runs to search for an allocation with fewer frequency conflicts.
7. **Evaluation:** Compares the initial DSATUR allocation with the best allocation obtained through optimisation.
8. **Output generation:** Exports the final frequency assignments to CSV and generates a geographical visualisation.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- NetworkX
- Matplotlib

## 5. Project Structure

```text
WIM/
│
├── data/
│   └── cells.csv
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── dataloader.py
│   ├── calculate_distance.py
│   ├── threshold_analytics.py
│   ├── interference_model.py
│   ├── allocation_algorithm.py
│   ├── optimizer.py
│   ├── evaluation.py
│   └── visualization.py
│
├── requirements.txt
├── README.md
└── func_test.py
```

The `outputs` directory is generated automatically when the application produces its results.

## 6. Installation

### Prerequisites

- Python 3.10 or later
- pip

### Clone or download the project

Navigate to the project directory:

```bash
cd WIM
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## 7. Input Dataset

The application accepts a CSV file containing cellular site information.

The dataset must contain the following columns:

| Column | Description |
|---|---|
| Cell_ID | Unique identifier for each cellular site |
| Easting | Easting coordinate in metres |
| Northing | Northing coordinate in metres |
| Longitude | Geographic longitude |
| Latitude | Geographic latitude |

Example:

```csv
Cell_ID,Easting,Northing,Longitude,Latitude
A,1000,2000,18.42,-33.92
B,1200,2200,18.43,-33.91
```

The coordinates in this example are illustrative. Actual site coordinates should be supplied in the dataset.

The application uses Easting and Northing for Euclidean distance calculations. Longitude and Latitude are retained as geographical attributes for visualisation and location information.

## 8. Running the Application

Navigate to the `src` directory:

```bash
cd src
```

Run the application using the default dataset:

```bash
python main.py
```

Alternatively, specify a different CSV dataset:

```bash
python main.py --input ../data/cells.csv
```


The input dataset can be changed through the command-line argument without modifying the frequency allocation algorithms.

## 9. Output Files

The application generates two main output files in its `outputs` directory.

### frequency_allocation.csv

Contains the final frequency assignment for each cellular site.

| Cell_ID | Frequency |
|---|---:|
| A | 110 |
| B | 115 |
| C | 114 |

### frequency_allocation.png

A geographical visualisation showing:

- Cellular site locations.
- Allocated frequencies, represented by different colours.
- Interference relationships between connected sites.
- Same-frequency conflicts, highlighted separately.

## 10. Modelling Assumptions

The application operates under the following assumptions:

1. Each cellular site must receive exactly one frequency.
2. Six frequencies are available: 110 to 115.
3. Sites within or at the selected proximity threshold are considered interference neighbours.
4. The median of all pairwise site distances is used as the proximity threshold in the current implementation.
5. Two connected sites sharing the same frequency constitute a frequency conflict.
6. Sites without an interference relationship may reuse frequencies.
7. Euclidean distance between Easting and Northing coordinates provides an approximation of geographical proximity.

The proximity threshold is a modelling assumption rather than a measured radio-frequency interference boundary.

