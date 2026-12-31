"""MovieScope command line.

    python main.py report
    python main.py similar "A Separation"
    python main.py recommend "Paytakht" "The Lizard"
    python main.py genre Comedy
"""
import argparse
from pathlib import Path

from src.analysis import genre_summary, make_charts, most_popular
from src.clean import add_weighted_score, load_clean_data
from src.recommender import Recommender

ROOT = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Explore Iranian movies and series")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("report", help="print summaries and save charts")
    similar = commands.add_parser("similar", help="find similar titles")
    similar.add_argument("title")
    recommend = commands.add_parser("recommend", help="suggest from titles you liked")
    recommend.add_argument("titles", nargs="+")
    genre = commands.add_parser("genre", help="best titles in a genre")
    genre.add_argument("name")
    args = parser.parse_args()

    df = add_weighted_score(load_clean_data(ROOT / "data" / "iranian_titles.csv"))

    if args.command == "report":
        print(f"{len(df)} titles after cleaning\n")
        print(genre_summary(df).to_string(), "\n")
        print(most_popular(df).to_string(index=False))
        make_charts(df, ROOT / "images")
        print("\nCharts saved in images/")
        return

    model = Recommender(df)
    try:
        if args.command == "similar":
            result = model.similar(args.title)
        elif args.command == "recommend":
            result = model.recommend(args.titles)
        else:
            result = model.top_by_genre(args.name)
    except ValueError as error:
        parser.error(str(error))

    print(result.to_string(index=False) if len(result) else "Nothing found.")


if __name__ == "__main__":
    main()





