"""
Utility functions for analyzing heatwave impacts on coastal communities.
Includes:
1. classify_risk: classify heatwave risk of communities basing on frequency
2. read_data: Load CSV community dataset
3. compute_correlation: Correlation between heatwave events and income
4. find_most_affected: Community with the highest number of events.
"""

import csv
import math

def classify_risk(data):
    """
    Classify heatwave risk level based on the number of heatwave events.

    This function assigns a categorical risk level ("High", "Medium", or "Low")
    according to the number of heatwave events recorded for a community. The
    thresholds used are:
      - 12 or more events → "High"
      - 6 to 11 events → "Medium"
      - fewer than 6 events → "Low"

    Args:
        data (dict): A dictionary containing community data. Must include the
            key "events" (int), representing the number of heatwave events.

    Returns:
        str: The risk classification ("High", "Medium", or "Low").
    """
    if data["events"] >= 12:
        return "High"
    elif data["events"] >= 6:
        return "Medium"
    else:
        return "Low"


def read_data(filepath):
    """
    Load coastal community data from a CSV file.

    This function reads a CSV file containing coastal community information,
    converts each row into a structured dictionary with proper data types, and
    returns a list of community records.

    Args:
        filepath (str): Path to the CSV file to read.

    Returns:
        list[dict]: A list of dictionaries where each dictionary represents a
            community and contains the keys:
            - "name" (str): Community name.
            - "lat" (float): Latitude value.
            - "lon" (float): Longitude value.
            - "events" (int): Number of recorded heatwave events.
            - "income" (int): Median income value.
    """
    out = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            out.append(
                {
                    "name": r["community"],
                    "lat": float(r["lat"]),
                    "lon": float(r["lon"]),
                    "events": int(r["heatwave_events"]),
                    "income": int(r["median_income"]),
                }
            )
    return out



def find_most_affected(data):
    """Return the community with the highest heatwave_events."""
    return max(data, key=lambda d: d["events"])


def compute_correlation(data):
    """
    Compute the Pearson correlation coefficient (r) between heatwave
    events and median income for a list of community records.

    Parameters
    data : list[dict]
        The dataset loaded by read_data(). Each dict must contain:
        "events" : int  - number of heatwave events
        "income" : int  - median household income

    Returns
    float
        Pearson correlation coefficient r (range: -1 to 1).
    """
    xs = [d["events"] for d in data]
    ys = [d["income"] for d in data]
    n = len(xs)

    mean_x = sum(xs) / n
    mean_y = sum(ys) / n

    cov = sum((xs[i] - mean_x) * (ys[i] - mean_y) for i in range(n))
    var_x = sum((x - mean_x)**2 for x in xs)
    var_y = sum((y - mean_y)**2 for y in ys)

    if var_x == 0 or var_y == 0:
        return 0   # no variability, r is undefined → return 0 for safety

    r = cov / math.sqrt(var_x * var_y)
    return r
    
