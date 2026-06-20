# ============================================================
#   app.py
#   IMDB Movie Recommendation System — Flask Web App
#   Run : python app.py
#   URL : http://127.0.0.1:5000
# ============================================================

from flask import Flask, render_template_string, request, jsonify
from recommendation import get_recommendations, get_all_movies, get_model_stats, get_movie_info

app = Flask(__name__)

# ============================================================
# HTML TEMPLATE (embedded — no separate templates folder needed)
# ============================================================

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🎬 IMDB Movie Recommendation System</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }

    body {
      font-family: 'Segoe UI', Arial, sans-serif;
      background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
      min-height: 100vh;
      color: #e0e0e0;
    }

    /* ---------- HEADER ---------- */
    header {
      background: linear-gradient(90deg, #e50914, #b20710);
      padding: 20px 40px;
      display: flex;
      align-items: center;
      gap: 15px;
      box-shadow: 0 4px 20px rgba(229,9,20,0.4);
    }
    header h1 { font-size: 26px; color: #fff; letter-spacing: 1px; }
    header span { font-size: 30px; }

    /* ---------- STATS BAR ---------- */
    .stats-bar {
      background: rgba(255,255,255,0.05);
      border-bottom: 1px solid rgba(255,255,255,0.08);
      padding: 12px 40px;
      display: flex;
      gap: 30px;
      flex-wrap: wrap;
    }
    .stat-item { font-size: 13px; color: #aaa; }
    .stat-item span { color: #f5c518; font-weight: bold; }

    /* ---------- MAIN ---------- */
    main { max-width: 1100px; margin: 0 auto; padding: 40px 20px; }

    /* ---------- SEARCH SECTION ---------- */
    .search-section {
      background: rgba(255,255,255,0.05);
      border: 1px solid rgba(255,255,255,0.1);
      border-radius: 16px;
      padding: 36px;
      margin-bottom: 40px;
    }
    .search-section h2 { font-size: 20px; color: #f5c518; margin-bottom: 6px; }
    .search-section p  { font-size: 14px; color: #888; margin-bottom: 24px; }

    .form-row {
      display: flex;
      gap: 16px;
      flex-wrap: wrap;
      align-items: flex-end;
    }
    .form-group { display: flex; flex-direction: column; gap: 8px; flex: 1; min-width: 220px; }
    label { font-size: 13px; color: #aaa; font-weight: 600; letter-spacing: 0.5px; }

    select, input[type="number"] {
      padding: 12px 16px;
      background: #0f0f1a;
      border: 1px solid rgba(255,255,255,0.15);
      border-radius: 8px;
      color: #e0e0e0;
      font-size: 15px;
      outline: none;
      transition: border-color 0.2s;
    }
    select:focus, input[type="number"]:focus { border-color: #e50914; }

    .btn {
      padding: 13px 32px;
      background: linear-gradient(135deg, #e50914, #b20710);
      color: #fff;
      border: none;
      border-radius: 8px;
      font-size: 16px;
      font-weight: bold;
      cursor: pointer;
      transition: transform 0.15s, box-shadow 0.15s;
      white-space: nowrap;
    }
    .btn:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(229,9,20,0.45); }
    .btn:active { transform: translateY(0); }

    /* ---------- INPUT MOVIE CARD ---------- */
    .input-card {
      background: linear-gradient(135deg, rgba(245,197,24,0.08), rgba(229,9,20,0.06));
      border: 1px solid rgba(245,197,24,0.25);
      border-radius: 14px;
      padding: 24px 28px;
      margin-bottom: 30px;
    }
    .input-card .label { font-size: 11px; color: #f5c518; font-weight: bold;
                         letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 10px; }
    .input-card h3 { font-size: 22px; color: #fff; margin-bottom: 10px; }
    .meta { display: flex; gap: 20px; flex-wrap: wrap; font-size: 13px; color: #aaa; margin-bottom: 12px; }
    .meta span { display: flex; align-items: center; gap: 5px; }
    .badge {
      display: inline-block;
      background: rgba(229,9,20,0.2);
      border: 1px solid rgba(229,9,20,0.4);
      border-radius: 20px;
      padding: 3px 12px;
      font-size: 12px;
      color: #ff6b6b;
      margin: 2px;
    }
    .storyline-text { font-size: 14px; color: #bbb; line-height: 1.7; margin-top: 10px; }

    /* ---------- RECOMMENDATIONS GRID ---------- */
    .recs-header {
      font-size: 18px;
      color: #f5c518;
      margin-bottom: 20px;
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .recs-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 20px;
    }

    .rec-card {
      background: rgba(255,255,255,0.04);
      border: 1px solid rgba(255,255,255,0.08);
      border-radius: 14px;
      padding: 22px;
      transition: transform 0.2s, border-color 0.2s, box-shadow 0.2s;
      position: relative;
    }
    .rec-card:hover {
      transform: translateY(-4px);
      border-color: rgba(229,9,20,0.4);
      box-shadow: 0 8px 30px rgba(229,9,20,0.15);
    }

    .rank-badge {
      position: absolute;
      top: -10px;
      left: 18px;
      background: linear-gradient(135deg, #e50914, #b20710);
      color: #fff;
      width: 28px; height: 28px;
      border-radius: 50%;
      display: flex; align-items: center; justify-content: center;
      font-size: 13px; font-weight: bold;
    }

    .rec-card h4 { font-size: 17px; color: #fff; margin-bottom: 10px; padding-top: 6px; }

    .sim-bar-wrap {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 10px;
    }
    .sim-label { font-size: 11px; color: #888; white-space: nowrap; }
    .sim-bar-bg {
      flex: 1;
      background: rgba(255,255,255,0.08);
      border-radius: 10px;
      height: 6px;
      overflow: hidden;
    }
    .sim-bar-fill {
      height: 100%;
      border-radius: 10px;
      background: linear-gradient(90deg, #e50914, #f5c518);
    }
    .sim-score { font-size: 12px; color: #f5c518; font-weight: bold; white-space: nowrap; }

    .rec-meta { display: flex; gap: 14px; font-size: 13px; color: #999; margin-bottom: 10px; }
    .preview-text { font-size: 13px; color: #888; line-height: 1.6; }

    /* ---------- ERROR ---------- */
    .error-box {
      background: rgba(229,9,20,0.1);
      border: 1px solid rgba(229,9,20,0.3);
      border-radius: 10px;
      padding: 20px;
      color: #ff6b6b;
      text-align: center;
      font-size: 15px;
    }

    /* ---------- FOOTER ---------- */
    footer {
      text-align: center;
      padding: 30px;
      color: #444;
      font-size: 13px;
    }
  </style>
</head>
<body>

<!-- HEADER -->
<header>
  <span>🎬</span>
  <h1>IMDB Movie Recommendation System Using Storylines</h1>
</header>

<!-- STATS BAR -->
<div class="stats-bar">
  <div class="stat-item">Total Movies: <span>{{ stats.total_movies }}</span></div>
  <div class="stat-item">Unique Genres: <span>{{ stats.unique_genres }}</span></div>
  <div class="stat-item">Vocabulary Size: <span>{{ stats.vocabulary_size }}</span></div>
  <div class="stat-item">Similarity Matrix: <span>{{ stats.matrix_shape }}</span></div>
  <div class="stat-item">Avg Rating: <span>⭐ {{ stats.avg_rating }}</span></div>
  <div class="stat-item">Vectorizer: <span>{{ stats.vectorizer }}</span></div>
</div>

<!-- MAIN -->
<main>

  <!-- SEARCH FORM -->
  <div class="search-section">
    <h2>🔍 Find Similar Movies</h2>
    <p>Select a movie from the dropdown — recommendations are based on storyline, genre and director similarity.</p>

    <form method="POST" action="/">
      <div class="form-row">
        <div class="form-group">
          <label>SELECT MOVIE</label>
          <select name="movie_title" required>
            <option value="" disabled {% if not selected_movie %}selected{% endif %}>-- Choose a movie --</option>
            {% for movie in all_movies %}
              <option value="{{ movie }}" {% if movie == selected_movie %}selected{% endif %}>{{ movie }}</option>
            {% endfor %}
          </select>
        </div>

        <div class="form-group" style="max-width:140px;">
          <label>TOP N RESULTS</label>
          <input type="number" name="top_n" min="1" max="10"
                 value="{{ top_n if top_n else 5 }}">
        </div>

        <button type="submit" class="btn">🎯 Recommend</button>
      </div>
    </form>
  </div>

  <!-- RESULTS -->
  {% if result %}
    {% if result.error %}
      <div class="error-box">⚠️ {{ result.error }}</div>
    {% else %}

      <!-- INPUT MOVIE CARD -->
      <div class="input-card">
        <div class="label">📽️ You Selected</div>
        <h3>{{ result.input_movie.title }}</h3>
        <div class="meta">
          <span>⭐ {{ result.input_movie.rating }}</span>
          <span>📅 {{ result.input_movie.year }}</span>
          <span>🎬 {{ result.input_movie.director }}</span>
        </div>
        <div>
          {% for g in result.input_movie.genre.split(',') %}
            <span class="badge">{{ g.strip() }}</span>
          {% endfor %}
        </div>
        <p class="storyline-text">{{ result.input_movie.storyline }}</p>
      </div>

      <!-- RECOMMENDATIONS -->
      <div class="recs-header">
        🎯 Top {{ result.recommendations|length }} Recommended Movies
      </div>

      <div class="recs-grid">
        {% for rec in result.recommendations %}
        <div class="rec-card">
          <div class="rank-badge">{{ rec.rank }}</div>

          <h4>{{ rec.title }}</h4>

          <!-- Similarity bar -->
          <div class="sim-bar-wrap">
            <span class="sim-label">Match</span>
            <div class="sim-bar-bg">
              <div class="sim-bar-fill"
                   style="width: {{ [rec.similarity_score * 800, 100] | min }}%">
              </div>
            </div>
            <span class="sim-score">{{ rec.similarity_score }}</span>
          </div>

          <div class="rec-meta">
            <span>⭐ {{ rec.rating }}</span>
            <span>📅 {{ rec.year }}</span>
          </div>

          <div style="margin-bottom:10px;">
            {% for g in rec.genre.split(',') %}
              <span class="badge">{{ g.strip() }}</span>
            {% endfor %}
          </div>

          <p class="preview-text">{{ rec.storyline_preview }}</p>
        </div>
        {% endfor %}
      </div>

    {% endif %}
  {% endif %}

</main>

<footer>
  Built with Python · Flask · TF-IDF · Cosine Similarity &nbsp;|&nbsp; IMDB Movie Recommendation System
</footer>

</body>
</html>
"""

# ============================================================
# ROUTES
# ============================================================

@app.route('/', methods=['GET', 'POST'])
def index():
    """Home page — shows form and results."""
    all_movies    = get_all_movies()
    stats         = get_model_stats()
    result        = None
    selected_movie = None
    top_n         = 5

    if request.method == 'POST':
        selected_movie = request.form.get('movie_title', '').strip()
        top_n          = int(request.form.get('top_n', 5))

        if selected_movie:
            result = get_recommendations(selected_movie, top_n=top_n)

    return render_template_string(
        HTML_TEMPLATE,
        all_movies     = all_movies,
        stats          = stats,
        result         = result,
        selected_movie = selected_movie,
        top_n          = top_n
    )


@app.route('/api/recommend', methods=['GET'])
def api_recommend():
    """
    JSON API endpoint.
    Usage: GET /api/recommend?movie=Inception&top_n=5
    """
    movie = request.args.get('movie', '').strip()
    top_n = int(request.args.get('top_n', 5))

    if not movie:
        return jsonify({'error': 'Please provide movie parameter. E.g. /api/recommend?movie=Inception'}), 400

    result = get_recommendations(movie, top_n=top_n)
    return jsonify(result)


@app.route('/api/movies', methods=['GET'])
def api_movies():
    """JSON API — list all movies."""
    return jsonify({'movies': get_all_movies(), 'total': len(get_all_movies())})


@app.route('/api/stats', methods=['GET'])
def api_stats():
    """JSON API — model statistics."""
    return jsonify(get_model_stats())


# ============================================================
# RUN
# ============================================================

if __name__ == '__main__':
    print("=" * 60)
    print("  🎬 IMDB Movie Recommendation System")
    print("=" * 60)
    print("  URL  : http://127.0.0.1:5000")
    print("  API  : http://127.0.0.1:5000/api/recommend?movie=Inception")
    print("  Stop : Press CTRL+C")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
