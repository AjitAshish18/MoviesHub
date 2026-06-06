from duckduckgo_search import DDGS
import json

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

with DDGS() as ddgs:
    for title in movies_to_search:
        try:
            # Search for the movie poster
            # We add "movie poster official" to get good results
            query = f"{title} movie poster official"
            images = list(ddgs.images(query, max_results=1))
            if images:
                results[title] = images[0]['image']
                print(f"Found {title}: {results[title]}")
            else:
                results[title] = ""
                print(f"Not found: {title}")
        except Exception as e:
            results[title] = ""
            print(f"Error for {title}: {e}")

with open("poster_dict.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("DONE")
