
# MovieScope
Exploring Iranian movies and series with Python: genres, ratings, popularity, and a simple "what should I watch next?" recommender.

## Project Overview
Iranian cinema is famous for its films, but I wanted to look at it from a data point of view too. MovieScope cleans a small dataset, summarises genres and ratings, draws a few charts, and recommends titles similar to the ones you already like.

Built with **Pandas**, **Scikit-learn**, **Seaborn** and Matplotlib.

## Problem Statement

"I liked *A Separation*. What now?"

This project tries to answer that, along with a few related questions:
- Which genres show up most often?
- How do ratings differ between genres?
- How can we rank titles fairly when some have far fewer votes than others?

## Dataset Description

`data/iranian_titles.csv` holds 59 raw rows (57 unique titles: 42 movies and 15 series).

| Column | Meaning |
|---|---|
| `title` | English title |
| `type` | movie or series |
| `year` | Release year (Gregorian) |
| `director` | Director |
| `genres` | One or more, separated by `\|` |
| `sample_rating` | **Made-up** rating for demo purposes |
| `sample_votes` | **Made-up** vote count for demo purposes |

> **Please note:** the ratings and votes are randomly generated. They are not from IMDb or any other source, and they say nothing about how good a film really is. The title details were entered by hand and have not been checked against an official database. A few messy values were added on purpose to practise cleaning.

## Data Cleaning

- Check that all required columns exist
- Trim extra spaces and make `type` lowercase
- Remove duplicate titles
- Fill missing ratings and votes with the median for that type

## Exploratory Data Analysis

Titles with several genres are split so each genre is counted. For each one I look at the number of titles, the average rating and the total votes.

For popularity I use a weighted score, so a title with a handful of votes can't easily jump to the top:

`score = (v × R + m × C) / (v + m)`

Here `R` is the title's rating, `v` its votes, `C` the average rating and `m` the 60th percentile of votes.

The recommender turns genres, director and type into TF-IDF vectors and compares them with cosine similarity. Genres count twice because they matter most.

## Key Findings

Remember the ratings are synthetic, so only the findings about the *catalogue itself* mean something:

- Drama dominates: 40 of the 57 titles carry that tag. Comedy (10), Family (9) and History (9) come next.
- Fantasy and Biography are barely represented, so their averages shouldn't be compared with anything.
- With so many dramas, a drama with no second genre gets several near-identical matches. Richer features (plot, cast, keywords) would help a lot.

## Visualizations

![Titles per genre](images/genre_counts.png)
![Average rating per genre](images/genre_ratings.png)
![Rating distribution](images/rating_distribution.png)
![Votes vs rating](images/votes_vs_rating.png)
![Top titles](images/top_titles.png)

## How to Run

You need Python 3.9 or newer.

```bash
git clone https://github.com/DaryaKordeh/MovieScope.git
cd MovieScope
pip install -r requirements.txt

python main.py report                               # summaries and charts
python main.py similar "A Separation"               # similar titles
python main.py recommend "Paytakht" "The Lizard"    # based on several likes
python main.py genre Comedy                         # best in a genre
```

Project layout:

```
MovieScope/
├── data/iranian_titles.csv
├── images/
├── src/
│   ├── clean.py
│   ├── analysis.py
│   └── recommender.py
├── main.py
└── requirements.txt
```

## Future Improvements
- Replace the sample numbers with real ratings from a source that allows reuse
- Add plot summaries and cast for better recommendations
- Support Persian titles and search
- Build a small web interface with Streamlit
- Add unit tests

## License

MIT (code).
