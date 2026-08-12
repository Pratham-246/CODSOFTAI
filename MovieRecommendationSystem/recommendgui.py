from pathlib import Path
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# 1. Dynamic path
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "movies.csv"


# ============================================================
# 2. Safe CSV loading
# ============================================================

try:
    movies = pd.read_csv(csv_path)

    if movies.empty:
        raise ValueError(
            "'movies.csv' is empty. Please add movie data."
        )

except FileNotFoundError:
    raise SystemExit(
        f"Error: 'movies.csv' not found in:\n{BASE_DIR}"
    )

except pd.errors.EmptyDataError:
    raise SystemExit(
        "Error: 'movies.csv' has no columns or data."
    )

except Exception as e:
    raise SystemExit(
        f"Error while loading CSV:\n{e}"
    )


# ============================================================
# 3. Check required columns
# ============================================================

if "title" not in movies.columns:
    raise SystemExit(
        "Error: CSV must contain a 'title' column."
    )

if "genre" in movies.columns:
    feature_column = "genre"

elif "genres" in movies.columns:
    feature_column = "genres"

else:
    raise SystemExit(
        "Error: CSV must contain either 'genre' or 'genres' column."
    )


# ============================================================
# 4. Clean data
# ============================================================

movies[feature_column] = (
    movies[feature_column]
    .fillna("")
    .astype(str)
)

movies["title"] = (
    movies["title"]
    .fillna("")
    .astype(str)
)


# ============================================================
# 5. TF-IDF Vectorization
# ============================================================

vectorizer = TfidfVectorizer(
    stop_words="english"
)

feature_vectors = vectorizer.fit_transform(
    movies[feature_column]
)


# ============================================================
# 6. Get individual genres for dropdown
# ============================================================

all_genres = set()

for genres in movies[feature_column]:

    # Supports:
    # Action Sci-Fi
    # Action, Sci-Fi
    # Action|Sci-Fi

    cleaned_genres = (
        genres
        .replace(",", " ")
        .replace("|", " ")
        .replace("/", " ")
    )

    for genre in cleaned_genres.split():

        genre = genre.strip()

        if genre:
            all_genres.add(genre)


genre_list = sorted(all_genres)


# ============================================================
# 7. Recommendation function
# ============================================================

def recommend_by_genre():

    user_genre = genre_combobox.get().strip()

    if not user_genre:

        messagebox.showwarning(
            "Genre Required",
            "Please select a genre."
        )

        return

    # Convert selected genre to TF-IDF vector
    user_vector = vectorizer.transform(
        [user_genre]
    )

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        user_vector,
        feature_vectors
    )[0]

    # Sort movies by similarity
    sorted_movies = sorted(
        enumerate(similarity_scores),
        key=lambda x: x[1],
        reverse=True
    )

    # Clear old results
    result_text.delete(
        "1.0",
        tk.END
    )

    result_text.insert(
        tk.END,
        f"Recommended Movies for '{user_genre}'\n"
    )

    result_text.insert(
        tk.END,
        "=" * 55 + "\n\n"
    )

    count = 0

    for movie_index, score in sorted_movies:

        # Ignore unrelated movies
        if score <= 0:
            continue

        movie_title = movies.iloc[
            movie_index
        ]["title"]

        movie_genre = movies.iloc[
            movie_index
        ][feature_column]

        count += 1

        result_text.insert(
            tk.END,
            f"{count}. {movie_title}\n"
        )

        result_text.insert(
            tk.END,
            f"   Genre: {movie_genre}\n"
        )

        result_text.insert(
            tk.END,
            f"   Similarity: {score:.2f}\n\n"
        )

        # Show top 5
        if count == 5:
            break

    # No recommendations
    if count == 0:

        result_text.insert(
            tk.END,
            "No movies found for this genre.\n\n"
        )

        result_text.insert(
            tk.END,
            "Try another genre such as:\n"
        )

        result_text.insert(
            tk.END,
            "Action, Comedy, Horror, Romance,\n"
        )

        result_text.insert(
            tk.END,
            "Sci-Fi, Drama, Animation, Fantasy."
        )


# ============================================================
# 8. Clear results
# ============================================================

def clear_results():

    genre_combobox.set("")

    result_text.delete(
        "1.0",
        tk.END
    )


# ============================================================
# 9. GUI Window
# ============================================================

window = tk.Tk()

window.title(
    "Movie Recommendation System"
)

window.geometry(
    "650x650"
)

window.resizable(
    False,
    False
)


# ============================================================
# 10. Title
# ============================================================

title_label = tk.Label(
    window,
    text="Movie Recommendation System",
    font=("Arial", 22, "bold")
)

title_label.pack(
    pady=25
)


# ============================================================
# 11. Instruction
# ============================================================

instruction_label = tk.Label(
    window,
    text="Select your favorite genre:",
    font=("Arial", 14)
)

instruction_label.pack(
    pady=5
)


# ============================================================
# 12. Genre Dropdown
# ============================================================

genre_combobox = ttk.Combobox(
    window,
    values=genre_list,
    state="readonly",
    font=("Arial", 13),
    width=30
)

genre_combobox.pack(
    pady=10
)


# ============================================================
# 13. Buttons
# ============================================================

button_frame = tk.Frame(
    window
)

button_frame.pack(
    pady=15
)


recommend_button = tk.Button(
    button_frame,
    text="Recommend Movies",
    font=("Arial", 12, "bold"),
    command=recommend_by_genre,
    padx=15,
    pady=8
)

recommend_button.grid(
    row=0,
    column=0,
    padx=10
)


clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    command=clear_results,
    padx=25,
    pady=8
)

clear_button.grid(
    row=0,
    column=1,
    padx=10
)


# ============================================================
# 14. Result Heading
# ============================================================

result_label = tk.Label(
    window,
    text="Recommendations:",
    font=("Arial", 14, "bold")
)

result_label.pack(
    pady=(10, 5)
)


# ============================================================
# 15. Result Text Box
# ============================================================

result_text = tk.Text(
    window,
    font=("Arial", 12),
    width=65,
    height=20,
    wrap=tk.WORD
)

result_text.pack(
    padx=20,
    pady=10
)


# ============================================================
# 16. Start GUI
# ============================================================

window.mainloop()