import urllib.request

urls = [
    "https://image.tmdb.org/t/p/w500/8ZTeNRA2W61FwX1aB9x2Z9eC0XQ.jpg", # Inception? maybe incorrect but let's test if TMDB returns 200 for random strings. Wait, TMDB returns 404 for random strings.
    "https://image.tmdb.org/t/p/w500/edv5CZvWj09upOsy2Y6IwObsVNl.jpg", # Inception
    "https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg", # Godfather
]

for u in urls:
    try:
        urllib.request.urlopen(u)
        print("OK: " + u)
    except Exception as e:
        print("FAIL: " + u + " " + str(e))
