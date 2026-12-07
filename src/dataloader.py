import pandas as pd

REQUIRED_COLUMNS = ["Cell_ID","Easting","Northing","Longitude","Latitude"]

 #Load cellular site data from a CSV file.
def load_cells(path):
    try:
        cells = pd.read_csv(path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Could not find input file: {path}")

    #Check that all required coluns exist.
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in cells.columns]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    #Check for missing values.
    if cells[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Input data contains missing values.")

    #Cell IDs must be unique.
    if cells["Cell_ID"].duplicated().any():
        raise ValueError( "Cell IDs must be unique.")

    #Coordinates must be numeric.
    coordinate_columns = ["Easting","Northing","Longitude","Latitude"]

    for column in coordinate_columns:
        cells[column] = pd.to_numeric(
            cells[column],
            errors="raise"
        )

    if not cells["Cell_ID"].map(lambda value: isinstance(value, str)).all():
        raise ValueError("Cell IDs must be strings.")
    
    return cells
