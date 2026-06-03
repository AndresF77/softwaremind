def top_fresh_movies(movie_list):
    movies = [{"id": m[0], "rating": m[1], "title": m[2], "certified_fresh": m[3]} for m in movie_list]
    fresh_movies = [m for m in movies if m["certified_fresh"]]
    fresh_movies.sort(key=lambda x: x["rating"], reverse=True)
    return [m["title"] for m in fresh_movies[:10]]


movie_list = [
    [1, 9.0, "Interstellar", True],
    [2, 8.5, "Fast and the Furious", True],
    [3, 7.0, "Random Movie", False],
    [4, 9.5, "The Dark Knight", True],
    [5, 6.5, "Some Old Movie", False],
    [6, 8.8, "Inception", True],
    [7, 7.5, "Comedy Flick", True],
    [8, 8.0, "Action Blast", False],
    [9, 9.2, "Avengers", True],
    [10, 8.7, "Guardians of Galaxy", True],
    [11, 7.8, "Indie Film", True]
]

print(top_fresh_movies(movie_list))