# pyrefly: ignore [missing-import]
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Database structure (list of dictionaries)
dummy_movies = [
  # Thrillers
  { 'id': 1, 'title': 'Inception', 'genre': 'thriller', 'language': 'english', 'industry': 'hollywood', 'color': '#1a2639' },
  { 'id': 2, 'title': 'Se7en', 'genre': 'thriller', 'language': 'english', 'industry': 'hollywood', 'color': '#2a221f' },
  { 'id': 3, 'title': 'Parasite', 'genre': 'thriller', 'language': 'korean', 'industry': 'other', 'color': '#203a43' },
  { 'id': 4, 'title': 'Kahaani', 'genre': 'thriller', 'language': 'hindi', 'industry': 'bollywood', 'color': '#870000' },
  { 'id': 5, 'title': 'Andhadhun', 'genre': 'thriller', 'language': 'hindi', 'industry': 'bollywood', 'color': '#590d22' },
  { 'id': 6, 'title': 'Vikram Vedha', 'genre': 'thriller', 'language': 'tamil', 'industry': 'tollywood', 'color': '#222831' }, # Tollywood/Kollywood technically but using user's requested mappings loosely, actually let's use user's explicit map: tamil=tollywood (Wait, user said "tollywood(for tamilmovies)". Technically Tamil is Kollywood and Telugu is Tollywood, but I will use exactly what user said or just map 'tollywood' to tamil/telugu movies to be safe, or just use industry='tollywood'). Let's use industry: 'tollywood'
  { 'id': 7, 'title': 'Ratsasan', 'genre': 'thriller', 'language': 'tamil', 'industry': 'tollywood', 'color': '#1e212d' },
  { 'id': 8, 'title': 'Memories', 'genre': 'thriller', 'language': 'malayalam', 'industry': 'other', 'color': '#3a4f41' },

  # Crime
  { 'id': 11, 'title': 'The Godfather', 'genre': 'crime', 'language': 'english', 'industry': 'hollywood', 'color': '#141e30' },
  { 'id': 12, 'title': 'Pulp Fiction', 'genre': 'crime', 'language': 'english', 'industry': 'hollywood', 'color': '#ffb703' },
  { 'id': 13, 'title': 'Gangs of Wasseypur', 'genre': 'crime', 'language': 'hindi', 'industry': 'bollywood', 'color': '#d90429' },
  { 'id': 14, 'title': 'Kaithi', 'genre': 'crime', 'language': 'tamil', 'industry': 'tollywood', 'color': '#023047' },
  { 'id': 15, 'title': 'Vada Chennai', 'genre': 'crime', 'language': 'tamil', 'industry': 'tollywood', 'color': '#2b2d42' },
  { 'id': 16, 'title': 'KGF: Chapter 1', 'genre': 'crime', 'language': 'kannada', 'industry': 'sandalwood', 'color': '#3b2f2f' },
  { 'id': 17, 'title': 'KGF: Chapter 2', 'genre': 'crime', 'language': 'kannada', 'industry': 'sandalwood', 'color': '#4a3b32' },

  # Romance
  { 'id': 21, 'title': 'Titanic', 'genre': 'romance', 'language': 'english', 'industry': 'hollywood', 'color': '#00b4d8' },
  { 'id': 22, 'title': 'Dilwale Dulhania Le Jayenge', 'genre': 'romance', 'language': 'hindi', 'industry': 'bollywood', 'color': '#ff7b54' },
  { 'id': 23, 'title': 'Yeh Jawaani Hai Deewani', 'genre': 'romance', 'language': 'hindi', 'industry': 'bollywood', 'color': '#f28482' },
  { 'id': 24, 'title': 'Sita Ramam', 'genre': 'romance', 'language': 'telugu', 'industry': 'tollywood', 'color': '#ffb5a7' },
  { 'id': 25, 'title': '96', 'genre': 'romance', 'language': 'tamil', 'industry': 'tollywood', 'color': '#e5989b' },
  { 'id': 26, 'title': 'Premam', 'genre': 'romance', 'language': 'malayalam', 'industry': 'other', 'color': '#bc4749' },
  { 'id': 27, 'title': 'Praktan', 'genre': 'romance', 'language': 'bengali', 'industry': 'other', 'color': '#8ecae6' },

  # Mystery
  { 'id': 31, 'title': 'Shutter Island', 'genre': 'mystery', 'language': 'english', 'industry': 'hollywood', 'color': '#2b5876' },
  { 'id': 32, 'title': 'Drishyam', 'genre': 'mystery', 'language': 'malayalam', 'industry': 'other', 'color': '#3a4f41' },
  { 'id': 33, 'title': 'Drishyam', 'genre': 'mystery', 'language': 'hindi', 'industry': 'bollywood', 'color': '#264653' },
  { 'id': 34, 'title': 'U-Turn', 'genre': 'mystery', 'language': 'kannada', 'industry': 'sandalwood', 'color': '#118ab2' },
  { 'id': 35, 'title': 'Byomkesh Bakshi', 'genre': 'mystery', 'language': 'bengali', 'industry': 'other', 'color': '#4a3b32' },

  # Action & Adventure
  { 'id': 41, 'title': 'Mad Max: Fury Road', 'genre': 'action', 'language': 'english', 'industry': 'hollywood', 'color': '#e76f51' },
  { 'id': 42, 'title': 'War', 'genre': 'action', 'language': 'hindi', 'industry': 'bollywood', 'color': '#2a9d8f' },
  { 'id': 43, 'title': 'Baahubali: The Beginning', 'genre': 'adventure', 'language': 'telugu', 'industry': 'tollywood', 'color': '#f4a261' },
  { 'id': 44, 'title': 'Baahubali 2: The Conclusion', 'genre': 'adventure', 'language': 'telugu', 'industry': 'tollywood', 'color': '#e9c46a' },
  { 'id': 45, 'title': 'RRR', 'genre': 'action', 'language': 'telugu', 'industry': 'tollywood', 'color': '#d90429' },
  { 'id': 46, 'title': 'Pushpa: The Rise', 'genre': 'action', 'language': 'telugu', 'industry': 'tollywood', 'color': '#870000' },
  { 'id': 47, 'title': 'Kantara', 'genre': 'adventure', 'language': 'kannada', 'industry': 'sandalwood', 'color': '#9c6644' },

  # Ollywood (Odia)
  { 'id': 51, 'title': 'Daman', 'genre': 'adventure', 'language': 'odia', 'industry': 'ollywood', 'color': '#023047' },
  { 'id': 52, 'title': 'Pratikshya', 'genre': 'romance', 'language': 'odia', 'industry': 'ollywood', 'color': '#ffb703' },
  { 'id': 53, 'title': 'Sala Budha', 'genre': 'crime', 'language': 'odia', 'industry': 'ollywood', 'color': '#1e212d' },

  # Marvel Franchise
  { 'id': 61, 'title': 'Avengers: Endgame', 'genre': 'action', 'language': 'english', 'industry': 'marvel', 'color': '#2b2d42' },
  { 'id': 62, 'title': 'Iron Man', 'genre': 'action', 'language': 'english', 'industry': 'marvel', 'color': '#d90429' },
  { 'id': 63, 'title': 'Spider-Man: No Way Home', 'genre': 'adventure', 'language': 'english', 'industry': 'marvel', 'color': '#023047' },
  { 'id': 64, 'title': 'Black Panther', 'genre': 'action', 'language': 'english', 'industry': 'marvel', 'color': '#141e30' },
  { 'id': 65, 'title': 'Thor: Ragnarok', 'genre': 'adventure', 'language': 'english', 'industry': 'marvel', 'color': '#ffbe0b' },
]

def get_recommendations(target_genre, target_language, target_industry):
    """
    Filters the movie database based on genre, language, and industry.
    """
    # Dynamically assign images based on genre
    genre_images = {
        'thriller': '/images/thriller.png',
        'mystery': '/images/thriller.png',
        'crime': '/images/crime.png',
        'romance': '/images/romance.png',
        'action': '/images/action.png',
        'adventure': '/images/action.png',
        'fantasy': '/images/action.png'
    }
    
    for m in dummy_movies:
        m['image'] = genre_images.get(m['genre'], '')
        
        # Override specific famous movies with our new AI-generated realistic posters
        if m['title'] == 'The Godfather':
            m['image'] = '/images/godfather.png'
        elif m['title'] == 'Avengers: Endgame':
            m['image'] = '/images/avengers.png'
        elif m['title'] == 'Titanic':
            m['image'] = '/images/titanic.png'

    filtered = filter(
        lambda m: (target_genre == 'all' or target_genre == '' or m['genre'] == target_genre) and 
                  (target_language == 'all' or target_language == '' or m['language'] == target_language) and
                  (target_industry == 'all' or target_industry == '' or m['industry'] == target_industry), 
        dummy_movies
    )
    return list(filtered)

@app.route('/api/recommend', methods=['POST'])
def recommend():
    """
    API Endpoint accepting POST requests with JSON payload.
    """
    data = request.get_json() or {}
    
    target_genre = data.get('genre', 'all')
    target_language = data.get('language', 'all')
    target_industry = data.get('industry', 'all')
    
    results = get_recommendations(target_genre, target_language, target_industry)
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
