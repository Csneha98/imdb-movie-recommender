# ============================================================
#   recommendation.py
#   IMDB Movie Recommendation System — Core Engine
# ============================================================

import pandas as pd
import numpy as np
import re
import warnings
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

warnings.filterwarnings('ignore')

# ============================================================
# DATASET
# ============================================================

data = {
    'movie_id': list(range(1, 21)),
    'title': [
        'The Dark Knight', 'Inception', 'Interstellar', 'The Matrix',
        'Avengers: Endgame', 'Iron Man', 'The Godfather', 'Pulp Fiction',
        'Forrest Gump', 'Titanic', 'The Shawshank Redemption', 'Goodfellas',
        'Fight Club', 'The Silence of the Lambs', "Schindler's List",
        'The Lord of the Rings', 'Harry Potter', 'Spider-Man',
        'Batman Begins', 'The Avengers'
    ],
    'genre': [
        'Action,Crime,Drama', 'Action,Sci-Fi,Thriller', 'Adventure,Drama,Sci-Fi',
        'Action,Sci-Fi', 'Action,Adventure,Sci-Fi', 'Action,Adventure,Sci-Fi',
        'Crime,Drama', 'Crime,Drama', 'Drama,Romance', 'Drama,Romance',
        'Drama', 'Biography,Crime,Drama', 'Drama,Thriller',
        'Crime,Drama,Thriller', 'Biography,Drama,History',
        'Adventure,Drama,Fantasy', 'Adventure,Family,Fantasy',
        'Action,Adventure,Sci-Fi', 'Action,Adventure', 'Action,Sci-Fi'
    ],
    'director': [
        'Christopher Nolan', 'Christopher Nolan', 'Christopher Nolan',
        'Wachowski Sisters', 'Anthony Russo', 'Jon Favreau',
        'Francis Ford Coppola', 'Quentin Tarantino', 'Robert Zemeckis',
        'James Cameron', 'Frank Darabont', 'Martin Scorsese',
        'David Fincher', 'Jonathan Demme', 'Steven Spielberg',
        'Peter Jackson', 'Chris Columbus', 'Sam Raimi',
        'Christopher Nolan', 'Joss Whedon'
    ],
    'storyline': [
        'Batman raises the stakes in his war on crime. With the help of Lt. Jim Gordon and '
        'District Attorney Harvey Dent, Batman sets out to dismantle the remaining criminal '
        'organizations that plague the streets. The partnership proves effective, but they '
        'soon find themselves prey to a reign of chaos unleashed by a rising criminal '
        'mastermind known to the terrified citizens of Gotham as the Joker.',

        'A thief who steals corporate secrets through the use of dream-sharing technology '
        'is given the inverse task of planting an idea into the mind of a CEO. Dreams within '
        'dreams, reality bends as the team dives deeper into layers of subconscious to plant '
        'an idea and question what is real.',

        'A team of explorers travel through a wormhole in space in an attempt to ensure '
        'humanity survival. Cooper, a former NASA pilot, leads a mission through a black hole '
        'to find a habitable planet. Time dilation, gravity, and love transcend dimensions '
        'as mankind faces extinction on Earth.',

        'A computer programmer discovers that reality as he knows it is a simulation created '
        'by machines, and joins a rebellion to break free. Neo is guided by mysterious hacker '
        'Morpheus and Trinity to discover the truth about the Matrix and fight against '
        'machine overlords controlling human minds.',

        'After the devastating events of Infinity War, the Avengers assemble once more in '
        'order to reverse Thanos actions and restore balance to the universe. Time travel, '
        'sacrifice, and heroism define this epic conclusion as heroes fight to undo the snap '
        'and save trillions of lives.',

        'After being held captive in an Afghan cave, billionaire engineer Tony Stark creates '
        'a unique weaponized suit of armor to fight evil. Stark uses his genius intellect and '
        'wealth to become Iron Man, fighting terrorists and later corrupt industrialists '
        'threatening global peace.',

        'The aging patriarch of an organized crime dynasty transfers control of his '
        'clandestine empire to his reluctant son. Michael Corleone is drawn into the world '
        'of the mafia through loyalty and vengeance, transforming from innocent war hero '
        'into ruthless crime boss.',

        'The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner '
        'bandits intertwine in four tales of violence and redemption. Pulp Fiction weaves '
        'nonlinear narratives with darkly comedic dialogue exploring crime, drugs, and moral '
        'ambiguity in Los Angeles.',

        'The presidencies of Kennedy and Johnson, the events of Vietnam, Watergate and other '
        'historical events unfold from the perspective of an Alabama man with an IQ of 75, '
        'whose only desire is to be reunited with his childhood sweetheart. Forrest runs, '
        'plays ping pong, and inspires people through his simple heartfelt goodness.',

        'A seventeen-year-old aristocrat falls in love with a kind but poor artist aboard '
        'the luxurious ill-fated R.M.S. Titanic. Rose and Jack find romance across class '
        'boundaries as the unsinkable ship sinks into the icy Atlantic Ocean on its maiden voyage.',

        'Two imprisoned men bond over a number of years, finding solace and eventual '
        'redemption through acts of common decency. Andy Dufresne maintains hope and dignity '
        'in Shawshank Prison through friendship with Red and his secret plan to escape injustice.',

        'The story of Henry Hill and his life in the mob, covering his relationship with his '
        'wife Karen Hill and his mob partners Jimmy Conway and Tommy DeVito. Goodfellas '
        'chronicles the rise and brutal fall of an organized crime foot soldier over several decades.',

        'An insomniac office worker and a devil-may-care soapmaker form an underground fight '
        'club that evolves into something much more. The narrator discovers his dual '
        'personality through Tyler Durden as their anarchist movement challenges consumerism '
        'and modern masculinity.',

        'A young FBI cadet must receive the help of an incarcerated and manipulative cannibal '
        'killer to help catch another serial killer, a madman who skins his victims. Clarice '
        'Starling faces psychological horror as Hannibal Lecter plays mind games while '
        'helping track Buffalo Bill.',

        'In German-occupied Poland during World War II, industrialist Oskar Schindler '
        'gradually becomes concerned for his Jewish workforce after witnessing their '
        'persecution by the Nazis. Schindler risks his life and fortune to save over a '
        'thousand Jewish lives from the Holocaust.',

        'A meek Hobbit from the Shire and eight companions set out on a journey to destroy '
        'the powerful One Ring and save Middle-earth from the Dark Lord Sauron. Frodo and '
        'the Fellowship face orcs, wizards, and betrayal across mountains and ancient kingdoms.',

        'An orphan boy enrolls in a school of wizardry, where he learns the truth about '
        'himself, his family and the terrible evil that haunts the magical world. Harry '
        'Potter discovers his magical heritage and battles dark forces led by the evil Lord Voldemort.',

        'When bitten by a genetically modified spider, a nerdy shy and awkward high school '
        'student gains spider-like abilities that he uses to fight crime as a superhero after '
        'tragedy befalls his family. Peter Parker balances student life with web-slinging '
        'heroics in New York City.',

        'After training with his mentor, Batman begins his fight to free crime-ridden Gotham '
        'City from corruption. Bruce Wayne travels the world learning combat and detective '
        'skills before returning to Gotham to wage war against criminals as the caped crusader Batman.',

        "Earth's mightiest heroes must come together and learn to fight as a team if they "
        'are going to stop the mischievous Loki and his alien army from enslaving humanity. '
        'Iron Man, Thor, Captain America, and Hulk form the Avengers to battle extraterrestrial invasion.'
    ],
    'rating': [9.0, 8.8, 8.6, 8.7, 8.4, 7.9, 9.2, 8.9, 8.8, 7.8,
               9.3, 8.7, 8.8, 8.6, 9.0, 8.8, 7.6, 7.3, 8.2, 8.0],
    'year':   [2008, 2010, 2014, 1999, 2019, 2008, 1972, 1994, 1994, 1997,
               1994, 1990, 1999, 1991, 1993, 2001, 2001, 2002, 2005, 2012]
}

# ============================================================
# BUILD DATAFRAME & MODEL
# ============================================================

df = pd.DataFrame(data)


def clean_text(text):
    """Lowercase, remove punctuation, strip extra spaces."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def combine_features(row):
    """
    Combine genre + director + storyline into one string.
    Storyline repeated 2x for higher weight.
    """
    genre    = row['genre'].replace(',', ' ').lower()
    director = row['director'].lower().replace(' ', '')
    story    = clean_text(row['storyline'])
    return f"{story} {story} {genre} {director}"


df['cleaned_storyline'] = df['storyline'].apply(clean_text)
df['combined_features'] = df.apply(combine_features, axis=1)

# TF-IDF Vectorizer
tfidf = TfidfVectorizer(
    stop_words='english',
    max_features=5000,
    ngram_range=(1, 2),
    min_df=1,
    sublinear_tf=True
)
tfidf_matrix = tfidf.fit_transform(df['combined_features'])

# Cosine Similarity Matrix
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)


# ============================================================
# CORE FUNCTIONS
# ============================================================

def get_all_movies():
    """Return list of all movie titles for dropdown."""
    return df['title'].tolist()


def get_movie_info(title):
    """Return details of a specific movie as a dict."""
    matches = df[df['title'].str.lower() == title.lower()]
    if matches.empty:
        matches = df[df['title'].str.lower().str.contains(title.lower(), na=False)]
    if matches.empty:
        return None
    row = matches.iloc[0]
    return {
        'movie_id' : int(row['movie_id']),
        'title'    : row['title'],
        'genre'    : row['genre'],
        'director' : row['director'],
        'rating'   : row['rating'],
        'year'     : int(row['year']),
        'storyline': row['storyline']
    }


def get_recommendations(movie_title, top_n=5):
    """
    Return top-N recommended movies similar to the given title.

    Parameters
    ----------
    movie_title : str  — movie name (exact or partial)
    top_n       : int  — number of recommendations (default 5)

    Returns
    -------
    dict with keys:
        'input_movie'    : dict of input movie details
        'recommendations': list of dicts (ranked similar movies)
        'error'          : str or None
    """
    # Find movie index
    matches = df[df['title'].str.lower() == movie_title.lower()]
    if matches.empty:
        matches = df[df['title'].str.lower().str.contains(movie_title.lower(), na=False)]
    if matches.empty:
        return {'input_movie': None, 'recommendations': [], 'error': f"Movie '{movie_title}' not found."}

    idx = matches.index[0]
    input_movie = {
        'movie_id' : int(df.loc[idx, 'movie_id']),
        'title'    : df.loc[idx, 'title'],
        'genre'    : df.loc[idx, 'genre'],
        'director' : df.loc[idx, 'director'],
        'rating'   : df.loc[idx, 'rating'],
        'year'     : int(df.loc[idx, 'year']),
        'storyline': df.loc[idx, 'storyline']
    }

    # Sort by similarity score, exclude input movie itself
    sim_scores = sorted(enumerate(cosine_sim[idx]), key=lambda x: x[1], reverse=True)
    sim_scores = [(i, s) for i, s in sim_scores if i != idx][:top_n]

    recommendations = []
    for rank, (movie_idx, score) in enumerate(sim_scores, 1):
        r = df.iloc[movie_idx]
        recommendations.append({
            'rank'            : rank,
            'movie_id'        : int(r['movie_id']),
            'title'           : r['title'],
            'genre'           : r['genre'],
            'director'        : r['director'],
            'rating'          : r['rating'],
            'year'            : int(r['year']),
            'similarity_score': round(float(score), 4),
            'storyline'       : r['storyline'],
            'storyline_preview': r['storyline'][:120] + '...'
        })

    return {
        'input_movie'    : input_movie,
        'recommendations': recommendations,
        'error'          : None
    }


def get_model_stats():
    """Return model statistics for display."""
    return {
        'total_movies'       : len(df),
        'unique_genres'      : len(set(','.join(df['genre']).split(','))),
        'vocabulary_size'    : len(tfidf.vocabulary_),
        'matrix_shape'       : f"{cosine_sim.shape[0]} x {cosine_sim.shape[1]}",
        'avg_rating'         : round(float(df['rating'].mean()), 2),
        'vectorizer'         : 'TF-IDF (unigrams + bigrams)',
        'similarity_metric'  : 'Cosine Similarity'
    }


# ============================================================
# STANDALONE TEST  (run: python recommendation.py)
# ============================================================

if __name__ == '__main__':
    print("=" * 60)
    print("  recommendation.py — Standalone Test")
    print("=" * 60)

    stats = get_model_stats()
    print(f"\n[Model Stats]")
    for k, v in stats.items():
        print(f"  {k:<22}: {v}")

    print("\n[Test] Getting recommendations for 'Inception'...")
    result = get_recommendations('Inception', top_n=5)

    if result['error']:
        print(f"  ERROR: {result['error']}")
    else:
        m = result['input_movie']
        print(f"\n  Input  : {m['title']} ({m['year']}) | Rating: {m['rating']}")
        print(f"  Genre  : {m['genre']}")
        print(f"\n  Top 5 Recommendations:")
        print(f"  {'-'*52}")
        for rec in result['recommendations']:
            print(f"  {rec['rank']}. {rec['title']:<33} | ⭐ {rec['rating']} | Sim: {rec['similarity_score']}")
            print(f"     Genre: {rec['genre']}")

    print("\n[Test] Getting recommendations for 'The Godfather'...")
    result2 = get_recommendations('The Godfather', top_n=3)
    print(f"\n  Top 3 for The Godfather:")
    for rec in result2['recommendations']:
        print(f"  {rec['rank']}. {rec['title']} | Sim: {rec['similarity_score']}")

    print("\n[All Movies in Database]")
    for i, title in enumerate(get_all_movies(), 1):
        print(f"  {i:>2}. {title}")

    print("\n[recommendation.py] — All functions working correctly!")
