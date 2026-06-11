import pandas as pd
import joblib

# =========================
# LOAD MODEL & DATA
# =========================

knn = joblib.load("models/knn_model.pkl")

final_features = joblib.load("models/final_features.pkl")

df = joblib.load("models/spotify_df.pkl")

# =========================
# RECOMMENDATION FUNCTION
# =========================

def recommend_songs(song_name, n_recommendations=5):

    # cari index lagu
    song_index = df[
        df['track_name'] == song_name.lower()
    ].index[0]

    # ambil vector lagu
    song_vector = final_features.iloc[[song_index]]

    # cari lagu mirip
    distances, indices = knn.kneighbors(
        song_vector,
        n_neighbors=n_recommendations + 1
    )

    recommendations = []

    # ambil hasil recommendation
    for i, idx in enumerate(indices[0][1:]):

        recommendations.append({
            'track_name': df.iloc[idx]['track_name'],
            'artist': df.iloc[idx]['track_artist'],
            'genre': df.iloc[idx]['playlist_genre'],
            'similarity_distance': distances[0][i+1]
        })

    return pd.DataFrame(recommendations)

# =========================
# USER INPUT
# =========================

song = input("Masukkan nama lagu: ")

# =========================
# RUN RECOMMENDATION
# =========================

try:

    result = recommend_songs(song)

    print("\n=== REKOMENDASI LAGU ===\n")

    for i, row in result.iterrows():

        print(
            f"{i+1}. "
            f"{row['track_name']} - "
            f"{row['artist']} "
            f"({row['genre']})"
        )

except:

    print("\nLagu tidak ditemukan di dataset.")