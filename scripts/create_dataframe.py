import os
from pathlib import Path
import pandas as pd

def load_or_build_combined(json_folder, output_file):
    """
    Combines all JSON files in `json_folder` into one DataFrame.
    If `output_file` already exists, loads it instead of rebuilding.
    """
    if os.path.exists(output_file):
        print(f"File already exists — loading {output_file} ...")
        df = pd.read_csv(output_file)
    else:
        print("Building new combined DataFrame from JSON files...")
        paths = Path(json_folder).glob("*.json")
        df = pd.DataFrame([pd.read_json(p, typ="series") for p in paths])
        print(f"Combined DataFrame saved to {output_file}")
        df.to_csv(output_file)

    print(f"Loaded {len(df):,} rows and {len(df.columns)} columns.")
    return df

# execute
if __name__ == "__main__":
    json_folder = "../data/speeches"
    output_file = "../data/all_speeches.csv"

    df = load_or_build_combined(json_folder, output_file)
