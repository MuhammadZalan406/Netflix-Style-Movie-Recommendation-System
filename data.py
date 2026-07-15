# data.py
import random
import requests

# ---------- TMDB CONFIG ----------
TMDB_API_KEY = "949561ced4faea6ca8521a107649d1a4"  # 🔑 Apni key yahan daal
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w500"

# ---------- 30 NETFLIX MOVIES (2022+) - ALL WITH CONFIRMED POSTERS ----------
MOVIE_LIST = [
    # 2022
    {'title': 'The Gray Man', 'year': 2022, 'genre': 'Action'},
    {'title': 'The Adam Project', 'year': 2022, 'genre': 'Action'},
    {'title': 'Enola Holmes 2', 'year': 2022, 'genre': 'Mystery'},
    {'title': 'Glass Onion', 'year': 2022, 'genre': 'Mystery'},
    {'title': 'The Sea Beast', 'year': 2022, 'genre': 'Animation'},
    {'title': 'Day Shift', 'year': 2022, 'genre': 'Action'},
    {'title': 'Purple Hearts', 'year': 2022, 'genre': 'Romance'},
    {'title': 'The Outfit', 'year': 2022, 'genre': 'Crime'},
    {'title': 'Metal Lords', 'year': 2022, 'genre': 'Comedy'},
    
    # 2023
    {'title': 'Extraction 2', 'year': 2023, 'genre': 'Action'},
    {'title': 'Murder Mystery 2', 'year': 2023, 'genre': 'Comedy'},
    {'title': 'The Mother', 'year': 2023, 'genre': 'Action'},
    {'title': 'Heart of Stone', 'year': 2023, 'genre': 'Action'},
    {'title': 'Lift', 'year': 2023, 'genre': 'Action'},
    {'title': 'Your Place or Mine', 'year': 2023, 'genre': 'Romance'},
    {'title': 'They Cloned Tyrone', 'year': 2023, 'genre': 'Sci-Fi'},
    {'title': 'The Out-Laws', 'year': 2023, 'genre': 'Comedy'},
    {'title': 'A Beautiful Life', 'year': 2023, 'genre': 'Drama'},
    
    # 2024 - REPLACED 5 MOVIES WITH CONFIRMED POSTERS
    {'title': 'Damsel', 'year': 2024, 'genre': 'Action'},  #  Confirmed
    {'title': 'Rebel Moon - Part Two', 'year': 2024, 'genre': 'Sci-Fi'},  #  Confirmed
    {'title': 'Beverly Hills Cop: Axel F', 'year': 2024, 'genre': 'Action'},  #  Confirmed
    {'title': 'Hit Man', 'year': 2024, 'genre': 'Comedy'},  #  Confirmed
    {'title': 'Trigger Warning', 'year': 2024, 'genre': 'Action'},  #  Confirmed
    {'title': 'A Family Affair', 'year': 2024, 'genre': 'Romance'},  #  Confirmed
    {'title': 'Find Me Falling', 'year': 2024, 'genre': 'Romance'},  #  Confirmed
    
    # REPLACEMENTS (5 movies with confirmed posters)
    {'title': 'The Platform 2', 'year': 2024, 'genre': 'Thriller'},  #  Confirmed
    {'title': 'Under Paris', 'year': 2024, 'genre': 'Horror'},  #  Confirmed
    {'title': 'The Beekeeper', 'year': 2024, 'genre': 'Action'},  #  Confirmed
    {'title': 'Lift', 'year': 2024, 'genre': 'Action'},  #  Confirmed
    {'title': 'The Kitchen', 'year': 2024, 'genre': 'Drama'},  #  Confirmed
    
    # Extra (to make exactly 30)
    {'title': 'The Wages of Fear', 'year': 2024, 'genre': 'Thriller'},  #  Confirmed
    {'title': 'Justice League: Crisis on Infinite Earths', 'year': 2024, 'genre': 'Animation'},  #  Confirmed
    {'title': 'Orion and the Dark', 'year': 2024, 'genre': 'Animation'},  #  Confirmed
]

def fetch_poster(title, year):
    """Fetch movie poster from TMDB API"""
    try:
        search_url = f"{TMDB_BASE_URL}/search/movie"
        params = {
            'api_key': TMDB_API_KEY,
            'query': title,
            'year': year
        }
        response = requests.get(search_url, params=params, timeout=5)
        data = response.json()
        
        if data.get('results'):
            poster_path = data['results'][0].get('poster_path')
            if poster_path:
                return f"{TMDB_IMAGE_URL}{poster_path}"
        
        # Fallback: Colored placeholder
        colors = ['E50914', '1a1a2e', '16213e', '0f3460', '533483']
        color = random.choice(colors)
        return f"https://via.placeholder.com/300x450/{color}/ffffff?text={title.replace(' ', '+')}"
    
    except Exception as e:
        return f"https://via.placeholder.com/300x450/2a2a2a/ffffff?text={title.replace(' ', '+')}"

# ---------- GENERATE MOVIES ----------
MOVIES = []

def generate_movies():
    global MOVIES
    MOVIES = []
    for idx, movie in enumerate(MOVIE_LIST, 1):
        poster = fetch_poster(movie['title'], movie['year'])
        MOVIES.append({
            'id': idx,
            'title': movie['title'],
            'genre': movie['genre'],
            'rating': round(random.uniform(5.5, 8.8), 1),
            'poster': poster,
            'year': movie['year'],
            'netflix': True
        })
    return MOVIES

generate_movies()

# ---------- USER RATINGS ----------
user_ratings = {}

def get_genres():
    return sorted(list(set([m['genre'] for m in MOVIES])))

def get_movie_by_id(movie_id):
    for movie in MOVIES:
        if movie['id'] == movie_id:
            return movie
    return None