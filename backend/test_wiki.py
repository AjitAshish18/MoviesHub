import urllib.request
import json
import urllib.parse

def get_poster(title):
    try:
        url = "https://en.wikipedia.org/w/api.php?action=query&prop=pageimages&format=json&piprop=original&titles=" + urllib.parse.quote(title + " (film)")
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req).read()
        data = json.loads(response)
        pages = data['query']['pages']
        for page_id in pages:
            if 'original' in pages[page_id]:
                return pages[page_id]['original']['source']
        
        # fallback to without (film)
        url2 = "https://en.wikipedia.org/w/api.php?action=query&prop=pageimages&format=json&piprop=original&titles=" + urllib.parse.quote(title)
        req2 = urllib.request.Request(url2, headers={'User-Agent': 'Mozilla/5.0'})
        response2 = urllib.request.urlopen(req2).read()
        data2 = json.loads(response2)
        pages2 = data2['query']['pages']
        for page_id in pages2:
            if 'original' in pages2[page_id]:
                return pages2[page_id]['original']['source']
    except Exception as e:
        print(e)
    return None

print(get_poster("Inception"))
print(get_poster("The Godfather"))
print(get_poster("Drishyam"))
