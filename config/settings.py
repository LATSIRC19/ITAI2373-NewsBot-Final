from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "BBC_News_Train.csv"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "newsbot_processed.csv"
CATEGORIES = ["business", "entertainment", "politics", "sport", "tech"]
RANDOM_STATE = 42
