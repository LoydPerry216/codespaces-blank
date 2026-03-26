movies = [
{"title": "Jurassic Park Rebirth", "genre": "Action"},
{"title": "Sucide Squad", "genre": "Action"},
{"title": "Daddy Daycare", "genre": "Comedy"},
{"title": "Friday", "genre": "Comedy"},
{"title": "The Nun", "genre": "Horror"},
{"title": "The Conjuring", "genre": "Horror"},
]
def nominate_movie(genre):
    recommedations = []

    for movie in movies:
        if movie["genre"].lower() == genre:
            recommedations.append(movie["title"])

    return recommedations

user_genre = input("Enter a movie genre(Action, Comedy, Horror):").lower()
results = nominate_movie(user_genre)

if len(results) > 0:
    print("Recommended movies:")
    for movie in results:
        print(movie)
else:
    print("Sorry, no movies found for that genre.")                                                                                                                                          