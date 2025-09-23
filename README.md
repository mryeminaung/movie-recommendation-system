# Movie Recommender System 🎬

A content-based movie recommender system that suggests movies similar to a user's selection. This project analyzes movie attributes like genre, keywords, cast, and director to find similarities between them.

---

## Features

- **Content-Based Filtering**: Recommends movies based on item attributes rather than user ratings.
- **Interactive UI**: A simple and clean user interface where you can select a movie from a dropdown list.
- **Top 6 Recommendations**: For any selected movie, the system fetches the top 6 most similar movies along with their posters.

---

## How It Works

The recommendation engine is built using a content-based filtering approach. Here's a breakdown of the methodology:

1.  **Data Preprocessing**: Movie data (genres, keywords, cast, crew) is cleaned and combined into a single "tags" feature for each movie.
2.  **Text Vectorization**: The "tags" text data is converted into numerical vectors using the **Bag of Words** technique.
3.  **Similarity Calculation**: **Cosine Similarity** is used to calculate a similarity score between every pair of movies. The resulting similarity matrix is a square matrix where each cell `(i, j)` represents the similarity between movie `i` and movie `j`.
4.  **Recommendation**: When a user selects a movie, the system looks up its similarity vector in the matrix, sorts the scores in descending order, and retrieves the top 5 movies with the highest scores.

---

## Technologies Used

- **Python**
- **Pandas & NumPy**: For data manipulation and numerical operations.
- **Scikit-learn**: For calculating cosine similarity.
- **NLTK**: For natural language processing tasks like stemming.
- **Streamlit**: For creating the interactive web application.
- **Jupyter Notebook**: For model development and experimentation.

---

## 🔥 Datasets Used

You can download the datasets from Kaggle:

- [TMDB 5000 Movies](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata?select=tmdb_5000_movies.csv)
- [TMDB 5000 Credits](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata?select=tmdb_5000_credits.csv)

---

## Project Structure

The project is organized with the model and the application logic separated for clarity.

```
.
├── 📂 .venv/ # Virtual environment files
├── 🐍 main.py # Main script to run the Streamlit web app
├── 📓 Movie recommendation sys.ipynb # Jupyter Notebook with all analysis and model building
├── 📦 movies.pkl # Pickled pandas DataFrame with processed movie data
├── 📦 movies_dict.pkl # Pickled dictionary version of the movie data
├── 🧠 similarity.pkl # Pickled cosine similarity matrix (the "model")
├── 📄 requirements.txt # List of required Python packages
└── 🚫 .gitignore               # Files to be ignored by Git
```

---

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

- Python 3.8 or higher
- pip

### Installation

1.  **Clone the repository:**

    ```sh
    git clone https://github.com/mryeminaung/movie-recommendation-system.git
    cd movie-recommendation-system
    ```

2.  **Create and activate a virtual environment:**

    ```sh
    # For macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate

    # For Windows
    python -m venv .venv
    .\.venv\Scripts\activate
    ```

3.  **Install the required dependencies:**

    ```sh
    pip install -r requirements.txt
    ```

---

## Usage

To run the movie recommender system, execute the `main.py` script using Streamlit:

```sh
streamlit run main.py
```
