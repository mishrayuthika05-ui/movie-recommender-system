import pandas as pd
import pickle
import ast

# 1. Load dataset (IMPORTANT: data folder se)
movies = pd.read_csv('data/tmdb_5000_movies.csv')
credits = pd.read_csv('data/tmdb_5000_credits.csv')

# 2. Merge
movies = movies.merge(credits, on='title')

# 3. Select useful columns
movies = movies[['movie_id','title','overview','genres','keywords','cast','crew']]

# 4. Remove missing values
movies.dropna(inplace=True)

# 5. Convert JSON-like string to list of names
def convert(text):
    L = []
    for i in ast.literal_eval(text):
        L.append(i['name'])
    return L

movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)

# top 3 cast only
movies['cast'] = movies['cast'].apply(lambda x: [i['name'] for i in ast.literal_eval(x)][:3])

# director extract
def fetch_director(text):
    L = []
    for i in ast.literal_eval(text):
        if i['job'] == 'Director':
            L.append(i['name'])
    return L

movies['crew'] = movies['crew'].apply(fetch_director)

# 6. Remove spaces (important for vectorization)
def collapse(L):
    return [i.replace(" ","") for i in L]

movies['genres'] = movies['genres'].apply(collapse)
movies['keywords'] = movies['keywords'].apply(collapse)
movies['cast'] = movies['cast'].apply(collapse)
movies['crew'] = movies['crew'].apply(collapse)

# 7. Create tags
movies['overview'] = movies['overview'].apply(lambda x: x.split())
movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']

# 8. Final dataset
new = movies[['movie_id','title','tags']]
new['tags'] = new['tags'].apply(lambda x: " ".join(x))

# 9. Save pickle file
pickle.dump(new, open('movie_list.pkl', 'wb'))

print("✅ movie_list.pkl created successfully")