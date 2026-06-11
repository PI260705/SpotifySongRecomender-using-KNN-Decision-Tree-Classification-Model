import pandas as pd
import joblib

# =========================
# LOAD MODEL & DATA
# =========================

model = joblib.load("models/decision_tree.pkl")

scaler = joblib.load("models/decision_tree_scaler.pkl")

df = joblib.load("models/spotify_df.pkl")

# =========================
# FEATURE LIST
# =========================

audio_features = [
    'danceability',
    'energy',
    'loudness',
    'speechiness',
    'acousticness',
    'instrumentalness',
    'liveness',
    'valence',
    'tempo'
]

# =========================
# PREDICT GENRE FUNCTION
# =========================

def predict_genre(song_name):

    song_row = df[
        df['track_name'].str.lower() == song_name.lower()
    ]

    if len(song_row) == 0:
        return None

    X = song_row[audio_features]

    X_scaled = scaler.transform(X)

    prediction = model.predict(X_scaled)

    return {
        "track_name": song_row.iloc[0]['track_name'],
        "artist": song_row.iloc[0]['track_artist'],
        "actual_genre": song_row.iloc[0]['playlist_genre'],
        "predicted_genre": prediction[0]
    }

# =========================
# RECOMMEND SONGS BY GENRE
# =========================

def recommend_by_genre(predicted_genre, n=5):

    recommendations = df[
        df['playlist_genre'] == predicted_genre
    ]

    recommendations = recommendations.sort_values(
        by='track_popularity',
        ascending=False
    )

    recommendations = recommendations[
        [
            'track_name',
            'track_artist',
            'playlist_genre',
            'track_popularity'
        ]
    ]

    recommendations = recommendations.drop_duplicates(
        subset=['track_name']
    )

    return recommendations.head(n)

# =========================
# USER INPUT
# =========================

song = input("Masukkan nama lagu: ")

# =========================
# RUN PREDICTION
# =========================

result = predict_genre(song)

if result is None:

    print("\nLagu tidak ditemukan di dataset.")

else:

    print("\n=== HASIL PREDIKSI GENRE ===\n")

    print(f"Lagu            : {result['track_name']}")
    print(f"Artist          : {result['artist']}")
    print(f"Genre Aktual    : {result['actual_genre']}")
    print(f"Genre Prediksi  : {result['predicted_genre']}")

    recommendations = recommend_by_genre(
        result['predicted_genre']
    )

    print("\n=== REKOMENDASI LAGU ===\n")

    for i, row in enumerate(
        recommendations.itertuples(),
        start=1
    ):

        print(
            f"{i}. "
            f"{row.track_name} - "
            f"{row.track_artist} "
            f"({row.playlist_genre})"
        )