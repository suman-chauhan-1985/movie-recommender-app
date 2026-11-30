from flask import Flask, request, render_template_string
import pickle

app = Flask(__name__)

# Saved model files load karein
df = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

def get_recommendations(movie_name):
    matches = df[df['Series_Title'].str.lower() == movie_name.strip().lower()]
    if matches.empty:
        return []
    idx = matches.index[0]
    scores = sorted(list(enumerate(similarity[idx])), key=lambda x: x[1], reverse=True)[1:11]
    return [df['Series_Title'].iloc[i[0]] for i in scores]

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head><title>Movie Recommender</title></head>
<body style="font-family: Arial; margin: 50px;">
    <h2>IMDB Movie Recommendation Engine</h2>
    <form method="POST">
        <label>Movie ka naam likhein (jaise: Inception, The Dark Knight):</label><br><br>
        <input type="text" name="movie" placeholder="Enter movie name..." required style="padding: 8px; width: 300px;">
        <button type="submit" style="padding: 8px 15px;">Recommend Top 10</button>
    </form>

    {% if movie_name %}
        <h3>Top 10 Recommendations for "{{ movie_name }}":</h3>
        {% if recs %}
            <ol>
                {% for r in recs %}
                    <li>{{ r }}</li>
                {% endfor %}
            </ol>
        {% else %}
            <p style="color: red;">Movie nahi mili. Spelling check karein.</p>
        {% endif %}
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    recs = []
    movie_name = ""
    if request.method == "POST":
        movie_name = request.form.get("movie")
        recs = get_recommendations(movie_name)
    return render_template_string(HTML_PAGE, recs=recs, movie_name=movie_name)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
