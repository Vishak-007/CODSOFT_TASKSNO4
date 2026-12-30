
# small movie dataset with genres
movies = {
    "Inception": ["action", "sci-fi", "thriller"],
    "Interstellar": ["sci-fi", "drama", "adventure"],
    "The Dark Knight": ["action", "crime", "drama"],
    "Avengers Endgame": ["action", "adventure", "sci-fi"],
    "Titanic": ["romance", "drama"],
    "The Notebook": ["romance", "drama"],
    "Toy Story": ["animation", "comedy", "family"],
    "Finding Nemo": ["animation", "adventure", "family"],
    "The Hangover": ["comedy"],
    "Joker": ["crime", "drama", "thriller"],
    "Frozen": ["animation", "family", "musical"],
    "Jurassic Park": ["adventure", "sci-fi", "thriller"],
    "La La Land": ["romance", "musical", "drama"],
    "Shutter Island": ["thriller", "mystery", "drama"],
    "Home Alone": ["comedy", "family"],
}


# content based filtering: count how many genres match
def recommend(liked_movie):
    liked_genres = movies[liked_movie]
    scores = []

    for movie, genres in movies.items():
        if movie == liked_movie:
            continue
        common = 0
        for g in genres:
            if g in liked_genres:
                common += 1
        if common > 0:
            scores.append((common, movie))

    scores.sort(reverse=True)
    return scores[:5]


print("Movie Recommendation System")
print("Movies available:")
for name in movies:
    print("-", name)

while True:
    choice = input("\nEnter a movie you like (or q to quit): ").strip()
    if choice.lower() == "q":
        break

    found = None
    for name in movies:
        if name.lower() == choice.lower():
            found = name

    if found is None:
        print("Sorry, that movie is not in the list.")
        continue

    results = recommend(found)
    if len(results) == 0:
        print("No similar movies found.")
    else:
        print("Because you liked " + found + ", you may also like:")
        for score, movie in results:
            print("-", movie, "(" + ", ".join(movies[movie]) + ")")
