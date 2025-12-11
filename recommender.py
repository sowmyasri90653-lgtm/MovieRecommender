import pandas as pd

# Load movie dataset
movies = pd.read_csv("movies.csv")

def recommend_movie(movie_title, n=5):
    if movie_title not in movies['title'].values:
        print("Movie not found in database.")
        return

    # Get genre of selected movie
    genre = movies[movies['title'] == movie_title]['genre'].values[0]

    # Recommend movies with same genre (excluding the selected movie)
    recommendations = movies[(movies['genre'] == genre) & (movies['title'] != movie_title)]
    
    if recommendations.empty:
        print("No recommendations found.")
        return

    print(f"\nBecause you liked '{movie_title}', you may also like:")
    for idx, row in recommendations.iterrows():
        print(f"- {row['title']} ({row['genre']})")

if __name__ == "__main__":
    print("=== Movie Recommendation System ===")
    while True:
        movie = input("\nEnter a movie title you like (or type 'exit' to quit): ")
        if movie.lower() == 'exit':
            break
        recommend_movie(movie)
