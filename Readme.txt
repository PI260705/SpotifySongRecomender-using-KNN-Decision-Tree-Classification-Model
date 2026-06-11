========================================
SPOTIFY PLAYLIST RECOMMENDATION SYSTEM
========================================

Project:
AI-Based Spotify Song Recommendation System using KNN

========================================
1. REQUIREMENTS
========================================

Pastikan sudah menginstall:

1. Python 3.10+
2. VS Code
3. Jupyter Extension VS Code

========================================
2. CREATE VIRTUAL ENVIRONMENT (VENV)
========================================

Buka terminal di folder project:

Windows:

python -m venv .venv

========================================
3. ACTIVATE VENV
========================================

Windows CMD:

.venv\Scripts\activate

Windows PowerShell:

.venv\Scripts\Activate.ps1

Jika berhasil, terminal akan berubah menjadi:

(.venv)

========================================
4. INSTALL REQUIRED LIBRARIES
========================================

Install semua library berikut:

pip install pandas numpy matplotlib seaborn scikit-learn rapidfuzz joblib notebook ipykernel

========================================
5. SET JUPYTER KERNEL
========================================

Jalankan:

python -m ipykernel install --user --name=spotify-recommender

========================================
6. SELECT KERNEL IN NOTEBOOK
========================================

Di VS Code:

1. Open notebook (.ipynb)
2. Klik tombol "Select Kernel" di kanan atas
3. Pilih:
   spotify-recommender

========================================
7. PROJECT STRUCTURE
========================================

spotify-playlist-recommender/
│
├── data/
│   ├── spotify_songs.csv
│   └── spotify_cleaned.csv
│
├── models/
│   ├── knn_model.pkl
│   ├── final_features.pkl
│   ├── spotify_df.pkl
│   ├── scaler.pkl
│   └── encoder.pkl
│
├── notebooks/
│   └── spotify_recommendation.ipynb
│
├── testModel.py
│
└── README.txt

========================================
8. RUN NOTEBOOK
========================================

Buka notebook:

spotify_recommendation.ipynb

Lalu jalankan cell dari atas ke bawah secara berurutan.

========================================
9. RUN TEST PROGRAM
========================================

Jalankan file:

python test.py

========================================
10. FITUR PROJECT
========================================

Project ini menggunakan:

- KNN (K-Nearest Neighbors)
- Cosine Similarity
- One Hot Encoding
- StandardScaler

Fitur sistem:

- Song recommendation
- Similar song search
- Genre-based recommendation
- Audio feature similarity

========================================
11. IMPORTANT NOTES
========================================

1. Pastikan dataset berada di folder:
   data/

2. Pastikan folder:
   models/
   sudah tersedia sebelum save model.

3. Jalankan notebook secara berurutan.
   Jangan lompat cell.

4. Jika ada error:
   ModuleNotFoundError

   install library yang belum ada menggunakan:
   pip install nama_library

========================================
12. AUTHOR: vian
========================================
