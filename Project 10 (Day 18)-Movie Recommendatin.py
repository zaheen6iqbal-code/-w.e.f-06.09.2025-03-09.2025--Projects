# Movie Ratings Aggregator & Simple Recommender (Noman & Abdul Sami):

#Objective: Manage movies and user ratings, compute movie stats, and give simple personalized
# recommendations.
#Mandatory features:
#Classes: Movie (id,title,genres), User (id,name,ratings dict movie_id→rating), RatingSystem (movies dict, users dict).
#Use lists/dicts for movies, users, and rating matrices (user→{movie:rating}).
#Methods: add_movie, add_user, add_rating, get_movie_averages(), recommend_for_user(user_id, top_n).
#Nested loops: compute per-movie averages by looping movies → loop users to sum ratings; for recommendations, for each candidate movie → loop other users to estimate score (collaborative step).
#Nested decisions: handle cold-start (user or movie with no ratings) by falling back to genre/popularity; tie-breaking by recency or avg rating.

class Movie:
    def __init__(self):
        self.id=int(input("Enter id:"))
        self.title=input("Enter title of Movie:")
        self.genres=input("Enter genres of Movie:")

    def Movie_details(self):
        M=[self.id,self.title,self.genres]
        print(M)

M=Movie()
user_id=1234
title=[]
Hollywood_Movie=[
    {'Hollywood_Movie1':{'title': 'Superman','genres':'Action,Thriller','ratings':'4.5'},
    'Hollywood_Movie2':{'title': 'Jurassice World','genres':'Action,fiction','ratings':'4.3'},
    'Hollywood_Movie3':{'title': 'Van Helsing','genres':'Action,Thriller,Horror','ratings':'4.0'},
    'Hollywood_Movie4':{'title': 'Captain America','genres':'Action,Thriller,Sci-fi','ratings':'3.9'}
                   
        }]

print(Hollywood_Movie[0]['Hollywood_Movie2']['title'])

while True:
    print("\n=== Welcome To Capri Cinema ===")
    print("1. Hollywood_Movies")
    print("2. Bollywood Movies")
    print("3. South Indian Movies")
    
    choice = input("Enter your choice: ")
    