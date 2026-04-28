"""Build a single consolidated CSV from the scenario-level dataset files."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT = DATA_DIR / "oran_dos_kpm_consolidated.csv"


def main() -> None:
    input_files = sorted(
        p for p in DATA_DIR.glob("*.csv") if p.name != OUTPUT.name
    )
    if not input_files:
        raise FileNotFoundError(f"No input CSV files found in {DATA_DIR}")

    frames = []
    for path in input_files:
        frame = pd.read_csv(path)
        frame["dataset_file"] = path.name
        frame["binary_class"] = frame["label"].astype(str).str.startswith("Benign")
        frame["binary_class"] = frame["binary_class"].map({True: "benign", False: "attack"})
        frames.append(frame)

    combined = pd.concat(frames, ignore_index=True)
    combined.to_csv(OUTPUT, index=False)
    print(f"Wrote {OUTPUT} with {len(combined):,} rows")


if __name__ == "__main__":
    main()
