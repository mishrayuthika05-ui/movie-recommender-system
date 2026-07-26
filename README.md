# 🎬 Movie Recommender System

A Content-Based Movie Recommendation System built using **Python, Streamlit, Pandas, and Scikit-learn**. The application recommends movies similar to the user's selected movie by analyzing textual features such as genres, keywords, cast, crew, and overview using **CountVectorizer** and **Cosine Similarity**.

## 🌐 Live Demo

**Streamlit App:**
https://mishrayuthika05-ui-movie-recommender-system-app-b5atfo.streamlit.app/

##  Features

*  Recommends 5 similar movies based on content.
*  Fast and interactive Streamlit interface.
*  Content-based filtering approach.
*  Uses CountVectorizer for text vectorization.
*  Calculates movie similarity using Cosine Similarity.
*  Easy to run locally or deploy on Streamlit Community Cloud.

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Pickle

---

##  Project Structure

```text
movie-recommender-system/
│── app.py
│── movie_list.pkl
│── requirements.txt
│── train.py
│── vectorize.py
│── movierecommendersystem.py
│── .gitignore
```

---

##  Dataset

This project uses the **TMDB 5000 Movies Dataset**.

The recommendation model is built using the following movie information:

* Overview
* Genres
* Keywords
* Top Cast
* Director

These features are combined into a single text representation before generating recommendations.

---

##  How It Works

1. Load the processed movie dataset.
2. Convert movie tags into numerical vectors using CountVectorizer.
3. Compute similarity scores using Cosine Similarity.
4. Select a movie from the dropdown menu.
5. Display the top 5 most similar movie recommendations.

---

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/mishrayuthika05-ui/movie-recommender-system.git
```

### 2. Navigate to the project folder

```bash
cd movie-recommender-system
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

---

##  Screenshots

![App Screenshot](https://github.com/mishrayuthika05-ui/movie-recommender-system/blob/main/Screenshot%202026-07-16%20125415.png?raw=true)



![movie recommender](https://github.com/mishrayuthika05-ui/movie-recommender-system/blob/main/Screenshot%202026-07-16%20125450.png?raw=true)

##  Future Improvements

* Add movie posters.
* Include movie ratings and release year.
* Add search autocomplete.
* Improve UI with a Netflix-inspired design.
* Implement hybrid recommendation techniques.

---

##  Author

**Yuthika Mishra**

* GitHub: https://github.com/mishrayuthika05-ui

---

## ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on Github. 
