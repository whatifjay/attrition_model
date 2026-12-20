"""Download the Kaggle Playground Series S6E12 competition data into data/raw/.

Requires Kaggle credentials (~/.kaggle/kaggle.json or KAGGLE_API_TOKEN) and
having accepted the competition rules on kaggle.com.
"""

import shutil
from pathlib import Path

import kagglehub

COMPETITION = "playground-series-s6e12"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def main() -> None:
    cache_path = Path(kagglehub.competition_download(COMPETITION))
    print("Path to competition files:", cache_path)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for f in cache_path.iterdir():
        if f.is_file():
            shutil.copy2(f, RAW_DIR / f.name)
            print("Copied", f.name, "->", RAW_DIR)


if __name__ == "__main__":
    main()
