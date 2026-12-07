#Setting up and uploading libraries

from pathlib import Path
from collections import Counter
import re

import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

BASE_DIR = Path.cwd()  # notebooks have no __file__, so use the working directory
DATA_FILE = BASE_DIR / "combined_classification_cleaned_df.csv"
OUTPUT_DIR = BASE_DIR / "results"
TABLE_DIR = OUTPUT_DIR   # tables and figures share one folder
FIGURE_DIR = OUTPUT_DIR
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ID_COL = "ia_no"
BPD_COL = "allegation_standardized"
LLM_COL = "alg_names"
SEVERITY_COL = "sev"
SOURCE_COL = "incident_type_x"

LABEL_ALIASES = {}

UNMAPPED_LABELS = {"UNMAPPED", "UNMAPPED BPD ALLEGATION", "UNKNOWN", "N/A", "NA", ""}