# Sistem Pakar Rekomendasi Beasiswa Mahasiswa
**Kelompok 10 — Mata Kuliah Artificial Intelligence (Semester III)**
- Sutriadi Muna Susanto (25210092)
- Afriansyah Rasjid (25210090)
- Adlan C. Mappadang (25210078)
- Faith Elijah Keloay (25210082)

## Pendekatan AI
1. **Rule-Based System (Forward Chaining):** Menyaring kelayakan administrasi dan syarat mutlak tiap beasiswa (`rules.json`).
2. **Fuzzy Logic Mamdani:** Menghitung skor kelayakan kontinu (0–100) berdasarkan IPK, penghasilan orang tua, dan jumlah tanggungan.

## Cara Menjalankan
1. Instal dependensi: `pip install streamlit numpy pandas scipy networkx scikit-fuzzy scikit-learn matplotlib openpyxl`
2. Konversi data uji: `python adaptor_kaggle.py`
3. Jalankan evaluasi model: `python evaluasi.py`
4. Jalankan aplikasi web: `streamlit run app.py`