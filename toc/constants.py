import os

FILE_PATHS = [
    "data/raw/TOC/TOC_20250703.csv",
    "data/raw/TOC/20250717_TOC.csv",
    "data/raw/TOC/20250718_TOC.csv"
]

OUTPUT_DIR = "experiments/exploratory/Efe/images"

COLORS = {
    "standard": "navy",
    "reagent": "green",
    "cleanup": "purple",
    "sample": ["orange", "red", "blue"]
}

SAMPLE_GROUP_PATTERNS = {
    "standard": "std",
    "reagent": "rw",
    "sample": "rsc",
    "cleanup": "clean up"
}
