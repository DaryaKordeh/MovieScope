"""Genre, rating and popularity analysis, plus the charts."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns


def genre_summary(df):
    # A title can have several genres, so give each genre its own row
    exploded = df.assign(genre=df["genres"].str.split("|")).explode("genre")
    summary = exploded.groupby("genre").agg(
        titles=("title", "count"),
        avg_rating=("sample_rating", "mean"),
        total_votes=("sample_votes", "sum"),
    )
    return summary.sort_values("titles", ascending=False).round(2)


def most_popular(df, n=10):
    columns = ["title", "type", "year", "sample_rating", "sample_votes", "score"]
    return df.nlargest(n, "score")[columns].round(2)


def save_plot(path):
    plt.tight_layout()
    plt.savefig(path, dpi=130)
    plt.close()


def make_charts(df, out_dir):
    out = Path(out_dir)
    out.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")
    genres = genre_summary(df).reset_index()

    plt.figure(figsize=(9, 5))
    sns.barplot(data=genres, x="titles", y="genre", color="#3b7ea1")
    plt.title("Number of titles per genre")
    save_plot(out / "genre_counts.png")

    plt.figure(figsize=(9, 5))
    ordered = genres.sort_values("avg_rating", ascending=False)
    sns.barplot(data=ordered, x="avg_rating", y="genre", color="#d9822b")
    plt.title("Average sample rating per genre")
    save_plot(out / "genre_ratings.png")

    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x="sample_rating", hue="type", multiple="stack", bins=12)
    plt.title("Distribution of sample ratings")
    save_plot(out / "rating_distribution.png")

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="sample_votes", y="sample_rating", hue="type")
    plt.xscale("log")
    plt.title("Sample votes vs. sample rating")
    save_plot(out / "votes_vs_rating.png")

    plt.figure(figsize=(9, 5))
    sns.barplot(data=most_popular(df), x="score", y="title", color="#4c956c")
    plt.title("Top 10 by weighted score (sample data)")
    save_plot(out / "top_titles.png")
