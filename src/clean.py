"""Load the raw CSV and tidy it up."""
import pandas as pd

REQUIRED = ["title", "type", "year", "director", "genres", "sample_rating", "sample_votes"]


def load_clean_data(path):
    df = pd.read_csv(path)

    missing = [col for col in REQUIRED if col not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")

    # Fix stray spaces and mixed capitalisation
    for col in ["title", "director", "genres"]:
        df[col] = df[col].str.strip()
    df["type"] = df["type"].str.strip().str.lower()

    df = df.drop_duplicates(subset=["title", "year", "type"])

    # Fill gaps with the median of the same type (movie / series)
    for col in ["sample_rating", "sample_votes"]:
        df[col] = df[col].fillna(df.groupby("type")[col].transform("median"))

    df["sample_votes"] = df["sample_votes"].astype(int)
    return df.reset_index(drop=True)


def add_weighted_score(df, quantile=0.6):
    """IMDb-style score: titles with few votes are pulled toward the average."""
    df = df.copy()
    mean_rating = df["sample_rating"].mean()
    min_votes = df["sample_votes"].quantile(quantile)
    votes = df["sample_votes"]
    df["score"] = (
        votes * df["sample_rating"] + min_votes * mean_rating
    ) / (votes + min_votes)
    return df
