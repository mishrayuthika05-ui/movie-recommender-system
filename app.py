import pickle
import streamlit as st
import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommender System")
st.write("Select a movie to get 5 similar movie recommendations.")

# ----------------------------
# Load Data
# ----------------------------
movies = pickle.load(open("movie_list.pkl", "rb"))
movies = pd.DataFrame(movies)

# ----------------------------
# Create Similarity Matrix
# ----------------------------
cv = CountVectorizer(max_features=5000, stop_words="english")

vectors = cv.fit_transform(movies["tags"]).toarray()

similarity = cosine_similarity(vectors)

# ----------------------------
# Recommendation Function
# ----------------------------
def recommend(movie):

    index = movies[movies["title"] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movies = []

    for i in distances[1:6]:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies


# ----------------------------
# UI
# ----------------------------
movie_list = movies["title"].values

selected_movie = st.selectbox(
    "Choose a movie",
    movie_list
)

if st.button("Show Recommendation"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write("✅", movie)