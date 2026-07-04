import pickle

movies = pickle.load(open("movie_list.pkl", "rb"))

print(type(movies))
print(movies.columns)