from imdb import Cinemagoer
import re
import os

ia = Cinemagoer()

# Read the current app.py
with open("app.py", "r", encoding="utf-8") as f:
    content = f.read()

# We will regex out the dummy_movies list and update it
# Alternatively, it's easier to just parse the movies, fetch their URLs, and dynamically replace them.
# I'll just write a script that generates a dict of { "title": "url" }
movies_to_search = [
    "Inception", "Se7en", "Parasite", "Kahaani", "Andhadhun", "Vikram Vedha", "Ratsasan", "Memories",
    "The Godfather", "Pulp Fiction", "Gangs of Wasseypur", "Kaithi", "Vada Chennai", "KGF: Chapter 1", "KGF: Chapter 2",
    "Titanic", "Dilwale Dulhania Le Jayenge", "Yeh Jawaani Hai Deewani", "Sita Ramam", "96", "Premam", "Praktan",
    "Shutter Island", "Drishyam", "U-Turn", "Byomkesh Bakshi",
    "Mad Max: Fury Road", "War", "Baahubali: The Beginning", "Baahubali 2: The Conclusion", "RRR", "Pushpa: The Rise", "Kantara",
    "Daman", "Pratikshya", "Sala Budha",
    "Avengers: Endgame", "Iron Man", "Spider-Man: No Way Home", "Black Panther", "Thor: Ragnarok"
]

results = {}

for title in movies_to_search:
    try:
        # Search for the movie
        search_results = ia.search_movie(title)
        if search_results:
            movie = search_results[0]
            ia.update(movie, info=['main'])
            if 'full-size cover url' in movie:
                results[title] = movie['full-size cover url']
            elif 'cover url' in movie:
                results[title] = movie['cover url']
            else:
                results[title] = ""
            print(f"Found {title}: {results[title]}")
        else:
            results[title] = ""
            print(f"Not found: {title}")
    except Exception as e:
        results[title] = ""
        print(f"Error for {title}: {e}")

# Now replace the dynamic assignment in app.py with a lookup dictionary
# Wait, let's just generate the python code for the dictionary and I will manually inject it into app.py
with open("poster_dict.txt", "w", encoding="utf-8") as f:
    f.write(repr(results))

print("DONE")
