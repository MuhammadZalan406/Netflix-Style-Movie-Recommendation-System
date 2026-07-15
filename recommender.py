# recommender.py
import numpy as np
import random
import pandas as pd
from data import MOVIES, user_ratings

class NetflixRecommender:
    def __init__(self):
        self.movies_df = pd.DataFrame(MOVIES)
        self.user_ratings = user_ratings
    
    def rate_movie(self, user_id, movie_id, rating):
        if user_id not in self.user_ratings:
            self.user_ratings[user_id] = {}
        self.user_ratings[user_id][movie_id] = rating
    
    def get_recommendations(self, user_id, n_recommendations=6):
        # If user has no ratings -> Show top rated movies
        if user_id not in self.user_ratings or len(self.user_ratings[user_id]) == 0:
            return self.movies_df.nlargest(n_recommendations, 'rating')[['id', 'title', 'genre', 'rating', 'poster']].to_dict('records')
        
        # Get user's rated movies
        user_rated = list(self.user_ratings[user_id].keys())
        
        # Calculate genre weights from user ratings
        genre_weights = {}
        for movie_id, rating in self.user_ratings[user_id].items():
            movie = self.movies_df[self.movies_df['id'] == movie_id]
            if not movie.empty:
                genre = movie.iloc[0]['genre']
                genre_weights[genre] = genre_weights.get(genre, 0) + rating
        
        # Normalize weights
        if genre_weights:
            max_weight = max(genre_weights.values())
            for genre in genre_weights:
                genre_weights[genre] /= max_weight
        
        # Score all unrated movies
        scores = []
        for _, movie in self.movies_df.iterrows():
            if movie['id'] in user_rated:
                continue
            
            genre_score = genre_weights.get(movie['genre'], 0) if genre_weights else 0
            rating_boost = (movie['rating'] - 5) / 4 * 0.3
            total_score = (genre_score * 0.7) + rating_boost + random.uniform(0, 0.02)
            scores.append((movie['id'], total_score))
        
        # Sort and get top N
        scores.sort(key=lambda x: x[1], reverse=True)
        recommended_ids = [movie_id for movie_id, _ in scores[:n_recommendations]]
        
        return self.movies_df[self.movies_df['id'].isin(recommended_ids)][['id', 'title', 'genre', 'rating', 'poster']].to_dict('records')
    
    def get_movie_by_id(self, movie_id):
        movie = self.movies_df[self.movies_df['id'] == movie_id]
        return movie.iloc[0].to_dict() if not movie.empty else None