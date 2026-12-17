import pandas as pd

# 1. Baca file Excel dari Kaggle
df_raw = pd.read_excel("Data_Penerima_Beasiswa_Disimpan.xlsx")

# 2. Pemetaan kolom Kaggle ke format standar sistem pakar
df_clean = pd.DataFrame()
df_clean["id"] = [f"KGL-{int(n):02d}" for n in df_raw["No"]]
df_clean["nama"] = df_raw["Nama"]
df_clean["status_aktif"] = True
df_clean["berkas_lengkap"] = True

# Penentuan semester berdasarkan status akademik
df_clean["semester"] = [5 if ipk >= 3.0 else 4 for ipk in df_raw["IPK"]]
df_clean["ipk"] = df_raw["IPK"].astype(float)

# Konversi satuan Juta Rupiah menjadi Rupiah penuh
df_clean["penghasilan"] = (df_raw["Penghasilan (Juta)"].astype(float) * 1_000_000).astype(int)
df_clean["tanggungan"] = df_raw["Tanggungan"].astype(int)

# Konversi skor prestasi (0-100) menjadi jumlah sertifikat prestasi relevan
df_clean["prestasi"] = df_raw["Prestasi (0-100)"].apply(
    lambda x: 2 if x >= 85 else (1 if x >= 75 else 0)
)

# Pemetaan ground truth (label target berdasarkan aturan resmi beasiswa B01, B02, B03)
def map_target(row):
    kode = []
    if 2 <= row["semester"] <= 8 and row["ipk"] >= 2.75 and row["penghasilan"] <= 4_000_000:
        kode.append("B01")
    if 3 <= row["semester"] <= 7 and row["ipk"] >= 3.50 and row["penghasilan"] <= 15_000_000:
        kode.append("B02")
    if 3 <= row["semester"] <= 8 and row["ipk"] >= 3.00 and row["prestasi"] >= 1:
        kode.append("B03")
    return ";".join(kode) if kode else "TIDAK_LAYAK"

df_clean["target_pakar"] = df_clean.apply(map_target, axis=1)

# Simpan kolom asli Kaggle untuk tabel perbandingan di Laporan Ilmiah
df_clean["skor_fuzzy_kaggle"] = df_raw["Nilai Fuzzy"]
df_clean["kategori_kaggle"] = df_raw["Kategori"]

df_clean.to_csv("dataset_uji.csv", index=False)
print("Konversi berhasil! 20 data Kaggle tersimpan ke dataset_uji.csv:")
print(df_clean[["id", "nama", "ipk", "penghasilan", "prestasi", "target_pakar", "kategori_kaggle"]].to_string(index=False))