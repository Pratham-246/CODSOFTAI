from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ============================================================
# 1. Dynamic path to avoid FileNotFoundError
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "movies.csv"

# ============================================================
# 2. Safe CSV loading
# ============================================================

try:
    movies = pd.read_csv(csv_path)

    if movies.empty:
        print("Error: 'movies.csv' is empty! Add movie data before running.")
        exit()

except FileNotFoundError:
    print(f"Error: 'movies.csv' not found in {BASE_DIR}")
    exit()

except pd.errors.EmptyDataError:
    print("Error: 'movies.csv' has no columns or data to parse.")
    exit()

# ============================================================
# 3. Check required columns
# ============================================================

if "title" not in movies.columns:
    print("Error: CSV must contain a 'title' column.")
    exit()

if "genre" in movies.columns:
    feature_column = "genre"

elif "genres" in movies.columns:
    feature_column = "genres"

else:
    print("Error: CSV must contain either 'genre' or 'genres' column.")
    exit()

# ============================================================
# 4. Clean genre data
# ============================================================

movies[feature_column] = movies[feature_column].fillna("").astype(str)

movies["title"] = movies["title"].fillna("").astype(str)

# ============================================================
# 5. Convert genres into TF-IDF vectors
# ============================================================

vectorizer = TfidfVectorizer(stop_words="english")

feature_vectors = vectorizer.fit_transform(
    movies[feature_column]
)

# ============================================================
# 6. Recommendation function based on GENRE
# ============================================================

def recommend_by_genre(user_genre, number_of_movies=5):

    user_genre = user_genre.strip()

    if not user_genre:
        print("Please enter a genre.")
        return

    # Convert user's genre into a TF-IDF vector
    user_vector = vectorizer.transform([user_genre])

    # Calculate similarity between entered genre and all movies
    similarity_scores = cosine_similarity(
        user_vector,
        feature_vectors
    )[0]

    # Sort movies by similarity score
    sorted_movies = sorted(
        enumerate(similarity_scores),
        key=lambda x: x[1],
        reverse=True
    )

    print(f"\nMovies recommended for genre: '{user_genre}'")
    print("-" * 50)

    count = 0

    for movie_index, score in sorted_movies:

        # Don't show movies with zero similarity
        if score <= 0:
            continue

        movie_title = movies.iloc[movie_index]["title"]
        movie_genre = movies.iloc[movie_index][feature_column]

        count += 1

        print(
            f"{count}. {movie_title}\n"
            f"   Genre: {movie_genre}\n"
            f"   Similarity: {score:.2f}\n"
        )

        if count == number_of_movies:
            break

    if count == 0:
        print(
            "No movies found for this genre.\n"
            "Try: Action, Comedy, Horror, Romance, Sci-Fi, "
            "Drama, Animation, Fantasy, or Thriller."
        )
# ============================================================
# 7. Display available genres
# ============================================================

def show_genres():

    print("\nAvailable Genres:")

    all_genres = set()

    for genres in movies[feature_column]:

        # Handles values such as:
        # "Action Sci-Fi"
        # "Comedy Family"
        parts = genres.replace(",", " ").split()

        for genre in parts:
            all_genres.add(genre)

    for genre in sorted(all_genres):
        print("-", genre)

# ============================================================
# 8. Main program
# ============================================================

if __name__ == "__main__":

    print("=" * 50)
    print("       MOVIE RECOMMENDATION SYSTEM")
    print("=" * 50)

    show_genres()

    print("\n")

    user_genre = input(
        "Enter your favorite genre: "
    )

    recommend_by_genre(user_genre)