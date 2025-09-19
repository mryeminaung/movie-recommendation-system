import streamlit as st
import pickle
import pandas as pd
import requests
import time
from urllib.parse import quote_plus

# --- Page Configuration ---
st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)

# --- Custom CSS Styling ---
st.markdown("""
<style>
    /* Main app background */
    .main {
        background-color: #1c1c1c;
        color: #ffffff;
    }
    /* Style the title and move it up */
    h1 {
        color: #e50914;
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: bold;
        text-align: center;
        padding-top: 0; 
        margin-top: -4rem;
    }
    /* Style the subheader for 'Recommendations for X' */
    h3 {
        text-align: center;
        font-family: 'Helvetica Neue', sans-serif;
    }
    /* Style the sidebar */
    .st-emotion-cache-16txtl3 {
        background-color: #2e2e2e;
    }
    /* Style for the movie recommendation cards */
    .movie-card {
        background-color: #2e2e2e;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        margin-bottom: 25px; /* Increased space between card rows */
        box-shadow: 0 4px 8px rgba(0,0,0,0.5);
        transition: transform .2s;
        height: 100%; 
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .movie-card:hover {
        transform: scale(1.05);
    }
    .movie-title {
        font-size: 16px;
        font-weight: bold;
        color: #ffffff;
        padding-top: 15px;
        height: 50px; 
        overflow: hidden;
        text-overflow: ellipsis;
    }
    /* Style for the clickable card link */
    a.card-link {
        text-decoration: none;
    }
    /* Style for the common tag badges */
    .tag-badge {
        background-color:#4F4F4F;
        color:white;
        border-radius:5px;
        padding: 4px 8px; /* More padding */
        margin: 3px; /* Add space between and below */
        display: inline-block;
    }
    /* Center the button in the sidebar */
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        border: 1px solid #e50914;
        color: #e50914;
        background-color: transparent;
    }
    .stButton>button:hover {
        border-color: #ffffff;
        color: #ffffff;
        background-color: #e50914;
    }
</style>
""", unsafe_allow_html=True)

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    retries = 3
    for i in range(retries):
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            poster_path = data.get('poster_path')
            if poster_path:
                return "https://image.tmdb.org/t/p/w500/" + poster_path
            else:
                return "https://via.placeholder.com/500x750.png?text=No+Image"
        except requests.exceptions.RequestException as e:
            print(f"API request failed: {e}. Retrying ({i+1}/{retries})...")
            time.sleep(1)
    return "https://via.placeholder.com/500x750.png?text=API+Error"

def recomend(movie):
    """Recommends 6 movies and returns their details and similarity scores."""
    movie_index = movies[movies['title'] == movie].index[0]
    distances = simi[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:7]

    recommended_movies_data = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        movie_title = movies.iloc[i[0]].title
        movie_poster = fetch_poster(movie_id)
        similarity_score = i[1]
        movie_details = movies.iloc[i[0]]
        
        recommended_movies_data.append({
            "title": movie_title,
            "poster": movie_poster,
            "score": similarity_score,
            "details": movie_details
        })
        
    return recommended_movies_data

# --- Load Data ---
movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
simi = pickle.load(open('similarity.pkl', 'rb'))

# --- UI Layout ---
st.title('MOVIE RECOMMENDER SYSTEM')

# Sidebar for controls
with st.sidebar:
    st.header("Find Your Next Movie  🎥")
    selected_movie_name = st.selectbox(
        'Select a movie you like from the list',
        movies['title'].values
    )
    recommend_button = st.button('Recommend')

# Main area for recommendations
if recommend_button:
    with st.spinner('Finding recommendations...'):
        recommended_movies = recomend(selected_movie_name)
    
    st.subheader(f"Top 6 Recommendations for: {selected_movie_name}")
    
    selected_movie_details = movies[movies['title'] == selected_movie_name].iloc[0]

    # Create two rows of three columns
    col1, col2, col3 = st.columns(3)
    col4, col5, col6 = st.columns(3)
    cols = [col1, col2, col3, col4, col5, col6]

    for i in range(6):
        with cols[i]:
            rec = recommended_movies[i]
            url_encoded_name = quote_plus(f"{rec['title']} movie")
            google_search_url = f"https://www.google.com/search?q={url_encoded_name}"
            
            st.markdown(
                f"""
                <a href="{google_search_url}" target="_blank" class="card-link">
                    <div class="movie-card">
                        <img src="{rec['poster']}" style="width:100%; border-radius: 7px;">
                        <p class="movie-title">{rec['title']}</p>
                    </div>
                </a>
                """,
                unsafe_allow_html=True
            )
            
            with st.expander("Why you might like this..."):
                st.write(f"**Similarity Score:**")
                st.progress(float(rec['score']))
                st.caption(f"{rec['score']*100:.0f}% Match")

                selected_tags = set(selected_movie_details['tags'].split())
                recommended_tags = set(rec['details']['tags'].split())
                common_tags = list(selected_tags.intersection(recommended_tags))
                
                if common_tags:
                    st.write("**Because you liked features like:**")
                    tags_html = "".join([f"<span class='tag-badge'>{tag}</span>" for tag in common_tags[:5]])
                    st.markdown(tags_html, unsafe_allow_html=True)

    st.markdown("---") # Visual separator

    # --- Similarity Chart ---
    st.subheader("Similarity Breakdown")

    # Prepare data for the chart
    chart_data = {
        'Movie': [rec['title'] for rec in recommended_movies],
        'Similarity': [rec['score'] for rec in recommended_movies]
    }
    chart_df = pd.DataFrame(chart_data).set_index('Movie')
    
    # Sort for better visualization
    chart_df = chart_df.sort_values(by='Similarity', ascending=True)

    st.bar_chart(chart_df, height=300)