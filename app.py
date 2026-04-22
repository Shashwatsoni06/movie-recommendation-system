import streamlit as st
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="AI Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ----------------------------
# LOAD MODEL FILES
# ----------------------------
df = pickle.load(open("df.pkl", "rb"))
indices = pickle.load(open("indices.pkl", "rb"))
tfidf = pickle.load(open("tfidf.pkl", "rb"))
tfidf_matrix = pickle.load(open("tfidf_matrix.pkl", "rb"))

# ----------------------------
# CUSTOM CSS (Futuristic UI)
# ----------------------------
st.markdown("""
<style>

/* GLOBAL FONT SIZE */
html, body, [class*="css"] {
    font-size: 20px;
}

/* APP BACKGROUND */
.stApp{
    background: linear-gradient(120deg,#0f2027,#203a43,#2c5364);
    color:white;
}

/* MAIN TITLE */
.title{
    font-size:90px;
    font-weight:800;
    text-align:center;
    color:#00e5ff;
    letter-spacing:2px;
}

/* SUBTITLE */
.subtitle{
    text-align:center;
    font-size:36px;
    color:#d0d0d0;
    margin-bottom:40px;
}

/* INPUT LABEL */
label[data-testid="stWidgetLabel"]{
    font-size:32px !important;
    font-weight:600;
}

/* SELECT BOX TEXT */
div[data-baseweb="select"] > div{
    font-size:22px;
}

/* BUTTON */
.stButton button{
    font-size:24px;
    padding:12px 30px;
    border-radius:10px;
}

/* MOVIE CARD */
.movie-card{
    background: rgba(255,255,255,0.05);
    padding:30px;
    border-radius:15px;
    text-align:center;
    backdrop-filter: blur(10px);
    box-shadow:0px 0px 15px rgba(0,0,0,0.4);
    font-size:22px;
}

.movie-card:hover{
    transform:scale(1.05);
    transition:0.3s;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# TITLE
# ----------------------------
st.markdown('<p class="title">🎬 AI Movie Recommender</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Discover movies powered by Machine Learning</p>', unsafe_allow_html=True)

st.write("")

# ----------------------------
# RECOMMENDATION FUNCTION
# ----------------------------
def recommend(movie):

    idx = indices[movie]

    sim_scores = cosine_similarity(
        tfidf_matrix[idx],
        tfidf_matrix
    ).flatten()

    sim_scores = sorted(
        list(enumerate(sim_scores)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    movie_indices = [i[0] for i in sim_scores]

    # FIX
    valid_indices = [i for i in movie_indices if i < len(df)]

    return df['title'].iloc[valid_indices]


# ----------------------------
# MOVIE INPUT
# ----------------------------
movie_list = df['title'].values

selected_movie = st.selectbox(
    "🎥 Choose a movie you like",
    movie_list
)

# ----------------------------
# BUTTON
# ----------------------------
if st.button("🚀 Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.write("")
    st.subheader("🍿 Recommended Movies")

    cols = st.columns(5)

    for col, movie in zip(cols, recommendations):
        with col:
            st.markdown(
                f"""
                <div class="movie-card">
                <h4>{movie}</h4>
                ⭐ AI Recommended
                </div>
                """,
                unsafe_allow_html=True
            )