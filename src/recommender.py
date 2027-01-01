"""A small content-based recommender using TF-IDF and cosine similarity."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class Recommender:
    def __init__(self, df):
        self.df = df.reset_index(drop=True)
        features = self.df.apply(self._features, axis=1)
        matrix = TfidfVectorizer(token_pattern=r"\S+").fit_transform(features)
        self.similarity = cosine_similarity(matrix)

    @staticmethod
    def _features(row):
        genres = row["genres"].lower().split("|")
        director = row["director"].lower().replace(" ", "_")
        # Genres are repeated so they weigh more than director or type
        return " ".join(genres * 2 + [director, row["type"]])

    def _find(self, title):
        matches = self.df.index[self.df["title"].str.lower() == title.strip().lower()]
        if len(matches) == 0:
            raise ValueError(f"'{title}' is not in the dataset")
        return matches[0]

    def similar(self, title, n=5):
        return self.recommend([title], n)

    def recommend(self, liked_titles, n=5):
        """Suggest titles close to everything the user liked."""
        if not liked_titles:
            raise ValueError("Give at least one title")
        liked = [self._find(t) for t in liked_titles]
        result = self.df.copy()
        result["similarity"] = self.similarity[liked].mean(axis=0)
        result = result.drop(index=liked)
        # Ties on similarity are broken by the weighted score
        result = result.sort_values(["similarity", "score"], ascending=False)
        columns = ["title", "type", "year", "genres", "similarity"]
        return result.head(n)[columns].round(2)

    def top_by_genre(self, genre, n=5):
        mask = self.df["genres"].str.lower().str.split("|").apply(
            lambda items: genre.strip().lower() in items
        )
        columns = ["title", "type", "year", "score"]
        return self.df[mask].nlargest(n, "score")[columns].round(2)
