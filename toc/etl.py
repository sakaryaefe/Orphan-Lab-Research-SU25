import pandas as pd
import numpy as np
import re
from constants import SAMPLE_GROUP_PATTERNS

def classify_row(row):
    label = str(row["RunLabel"]).lower()
    for group, pattern in SAMPLE_GROUP_PATTERNS.items():
        if pattern in label:
            return group.capitalize()
    return "Other"

def extract_conc(label):
    label = str(label).lower()
    match = re.search(r"(\d+)\s*ppm", label)
    if not match:
        match = re.search(r"std[#_]?(\d+)", label)
    return float(match.group(1)) if match else None

def process_toc_data(file_path):
    df = pd.read_csv(file_path, sep="\t", header=None)
    df = df[df[7] == "TOC"]

    df = df.rename(columns={
        0: "Date",
        1: "Time",
        4: "RunNumber", 
        5: "RunLabel", 
        8: "PeakArea",
        12: "SampleID"
    })

    df["Datetime"] = pd.to_datetime(df["Date"] + " " + df["Time"], format="%Y-%m-%d %H:%M:%S", errors="coerce")
    df = df[~df["RunNumber"].isin(["StDev", "Avg", "%RSD"])]
    df["RunNumber"] = df["RunNumber"].astype(int)

    df["Group"] = df.apply(classify_row, axis=1)
    std_df = df[df["Group"] == "Standard"].copy()
    std_df["Concentration"] = std_df["RunLabel"].apply(extract_conc)
    std_df = std_df.dropna(subset=["Concentration", "PeakArea"])

    if std_df.empty:
        return None, None, None, None

    x_std = std_df["PeakArea"].values
    y_std = std_df["Concentration"].values
    slope, intercept = np.polyfit(x_std, y_std, 1)
    df["Estimated_ppm"] = df["PeakArea"].apply(lambda x: slope * x + intercept)

    return df, std_df, slope, intercept
