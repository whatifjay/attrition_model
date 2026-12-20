"""Download the IBM HR Analytics Attrition dataset from Kaggle into data/raw/."""

import shutil
from pathlib import Path

import kagglehub

DATASET = "pavansubhasht/ibm-hr-analytics-attrition-dataset"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def main() -> None:
    cache_path = Path(kagglehub.dataset_download(DATASET))
    print("Path to dataset files:", cache_path)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for f in cache_path.iterdir():
        if f.is_file():
            shutil.copy2(f, RAW_DIR / f.name)
            print("Copied", f.name, "->", RAW_DIR)


if __name__ == "__main__":
    main()
