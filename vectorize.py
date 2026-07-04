import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Load processed data
movies = pickle.load(open('movie_list.pkl', 'rb'))

# 2. Text to vector conversion
cv = CountVectorizer(max_features=5000, stop_words='english')
vector = cv.fit_transform(movies['tags']).toarray()

# 3. Similarity matrix (cosine similarity)
similarity = cosine_similarity(vector)

# 4. Save similarity file
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("✅ similarity.pkl created successfully")