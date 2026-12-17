import json
import numpy as np
import pandas as pd
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score
from app import evaluate_student

with open("rules.json", "r", encoding="utf-8") as f:
    rules_data = json.load(f)

df = pd.read_csv("dataset_uji.csv")
hasil_list = []

y_true_labels = []
y_pred_labels = []

# Biner per kategori beasiswa untuk hitung Precision, Recall, F1
kategori = ["B01", "B02", "B03"]
y_true_bin = {k: [] for k in kategori}
y_pred_bin = {k: [] for k in kategori}

for _, row in df.iterrows():
    facts = {
        "status_aktif": str(row["status_aktif"]).strip().lower() == "true",
        "berkas_lengkap": str(row["berkas_lengkap"]).strip().lower() == "true",
        "semester": int(row["semester"]),
        "ipk": float(row["ipk"]),
        "penghasilan": int(row["penghasilan"]),
        "tanggungan": int(row["tanggungan"]),
        "prestasi": int(row["prestasi"]),
    }
    rekomendasi, _, fuzzy_score = evaluate_student(facts, rules_data)

    pred_codes = sorted([r["Kode"] for r in rekomendasi])
    target_raw = str(row["target_pakar"]).strip()
    target_codes = [] if target_raw == "TIDAK_LAYAK" else sorted(target_raw.split(";"))

    prediksi_str = ";".join(pred_codes) if pred_codes else "TIDAK_LAYAK"
    target_str = ";".join(target_codes) if target_codes else "TIDAK_LAYAK"

    y_true_labels.append(target_str)
    y_pred_labels.append(prediksi_str)

    for k in kategori:
        y_true_bin[k].append(1 if k in target_codes else 0)
        y_pred_bin[k].append(1 if k in pred_codes else 0)

    hasil_list.append({
        "ID": row["id"],
        "IPK": row["ipk"],
        "Penghasilan": row["penghasilan"],
        "Target_Pakar": target_str,
        "Prediksi_Sistem": prediksi_str,
        "Skor_Fuzzy": fuzzy_score,
        "Skor_Top1": rekomendasi[0]["Skor Kelayakan"] if rekomendasi else 0.0,
        "Status": "SESUAI" if prediksi_str == target_str else "TIDAK SESUAI"
    })

hasil_df = pd.DataFrame(hasil_list)
hasil_df.to_csv("hasil_evaluasi.csv", index=False)

print("=== 1. TABEL HASIL PENGUJIAN 20 KASUS UJI ===")
print(hasil_df.to_string(index=False))

exact_acc = accuracy_score(y_true_labels, y_pred_labels) * 100
print(f"\n=== 2. METRIK EVALUASI KESELURUHAN ===")
print(f"Exact Match Accuracy : {exact_acc:.2f}% ({sum(hasil_df['Status'] == 'SESUAI')}/{len(df)} kasus)")

print("\n=== 3. METRIK PER JENIS BEASISWA (PRECISION, RECALL, F1-SCORE) ===")
metrik_rows = []
for k in kategori:
    p = precision_score(y_true_bin[k], y_pred_bin[k], zero_division=0) * 100
    r = recall_score(y_true_bin[k], y_pred_bin[k], zero_division=0) * 100
    f1 = f1_score(y_true_bin[k], y_pred_bin[k], zero_division=0) * 100
    metrik_rows.append({"Kode": k, "Precision (%)": round(p, 2), "Recall (%)": round(r, 2), "F1-Score (%)": round(f1, 2)})

metrik_df = pd.DataFrame(metrik_rows)
metrik_df.to_csv("metrik_per_kelas.csv", index=False)
print(metrik_df.to_string(index=False))