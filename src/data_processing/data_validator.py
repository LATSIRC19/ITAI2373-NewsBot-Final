import pandas as pd

class DataValidator:
    @staticmethod
    def validate_and_clean(raw_df: pd.DataFrame) -> pd.DataFrame:
        df = raw_df.rename(columns={"ArticleId": "article_id", "Text": "content", "Category": "category"}).copy()
        df = df.dropna(subset=["content", "category"]).drop_duplicates(subset=["content"]).reset_index(drop=True)
        df["category"] = df["category"].astype(str).str.strip().str.lower()
        df["title"] = df["content"].str.split().str[:10].str.join(" ")
        return df
