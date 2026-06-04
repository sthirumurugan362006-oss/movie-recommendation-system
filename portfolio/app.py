from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

movies = pd.read_csv("movies.csv")

def recommend(movie_name):
    movie = movies[movies['title'].str.lower() == movie_name.lower()]

    if movie.empty:
        return []

    genre = movie.iloc[0]['genre']

    recommendations = movies[
        (movies['genre'] == genre) &
        (movies['title'].str.lower() != movie_name.lower())
    ]

    return recommendations['title'].head(5).tolist()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def get_recommendations():
    movie_name = request.form['movie']
    recommendations = recommend(movie_name)

    return render_template(
        'result.html',
        movie=movie_name,
        recommendations=recommendations
    )

if __name__ == '__main__':
    app.run(debug=True)