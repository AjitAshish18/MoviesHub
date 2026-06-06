import urllib.request
import urllib.parse
import re
import time

def get_tmdb_poster(title):
    try:
        url = "https://www.themoviedb.org/search?query=" + urllib.parse.quote(title)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})
        response = urllib.request.urlopen(req).read().decode('utf-8')
        
        # Look for the first poster image on the search results page
        # It usually looks like: <img class="poster" src="/t/p/w94_and_h141_bestv2/..."
        match = re.search(r'src=\"(/t/p/w94_and_h141_bestv2/[^\"]+\.jpg)\"', response)
        if not match:
            # Try a slightly different regex just in case
            match = re.search(r'src=\"(/t/p/[^\"]+\.jpg)\"', response)
            
        if match:
            poster_path = match.group(1)
            # We can request a higher resolution version by replacing the w94... part with w500
            poster_path = re.sub(r'/w\d+_and_h\d+_bestv2', '/w500', poster_path)
            # Sometimes it's just /w92/ or /w154/
            poster_path = re.sub(r'/w\d+/', '/w500/', poster_path)
            
            full_url = "https://image.tmdb.org" + poster_path
            return full_url
    except Exception as e:
        print(f"Error for {title}: {e}")
    return None

print(get_tmdb_poster("Inception"))
print(get_tmdb_poster("The Godfather"))
print(get_tmdb_poster("Drishyam"))
print(get_tmdb_poster("KGF: Chapter 1"))
