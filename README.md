# Prediksi Harga Rumah Jakarta

Project machine learning untuk prediksi harga properti di Jakarta. Dataset sekitar 11,000 rumah, model terbaik pakai Random Forest dengan R² score 0.77.

Tech stack: Python, pandas, scikit-learn, XGBoost, Flask.

---

## Dataset

Data scraping rumah di Jakarta dari platform properti online. Total 11,000 baris (jadi 9,138 setelah cleaning).

**Fitur:**
- Luas Bangunan & Luas Tanah (m²)
- Kamar Tidur & Kamar Mandi
- Garasi (ada/tidak)
- Lokasi (Jakarta Selatan, Barat, Utara, Timur, Pusat)

---

## Hasil Model

### Model Terbaik: Random Forest

- **R² Score**: 0.7698 (model bisa explain 77% variasi harga)
- **MAE**: Rp 1.68 Miliar (average error)
- **MAPE**: sekitar 15-20%

### Perbandingan Model

| Model | R² | MAE |
|-------|----|----|
| Random Forest | 0.7698 | 1.68 M |
| XGBoost | 0.7398 | 1.74 M |
| Linear Regression | 0.6561 | 2.49 M |

---

## Insights

Yang paling pengaruh ke harga:
1. Luas Tanah
2. Luas Bangunan  
3. Lokasi

Jakarta Selatan paling mahal (median ~5.5M), Jakarta Utara/Timur lebih murah.

---

## View Notebook

Notebook lengkap bisa dilihat di:
- [notebook/prediksi.ipynb](notebook/prediksi.ipynb) (GitHub viewer)
- Atau download dan buka dengan Jupyter Notebook

**Note:** Dataset tidak disertakan (privacy & ukuran besar). Notebook ini untuk showcase analisis dan code, bukan untuk reproduction.

---

## Local Setup (Optional)

Kalau mau run locally dengan dataset sendiri:

```bash
git clone https://github.com/fathiryasyaa/ml-house-price-prediction-jakarta.git
cd ml-house-price-prediction-jakarta

# Setup environment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Siapkan data Excel di folder data/ (lihat data/README.md)
# Run notebook
jupyter notebook

# Run web app (after generating model.pkl)
cd web
python app.py
```

---

## Struktur Folder

```
Prediksi_Harga_Rumah/
├── data/                  # Dataset Excel (ga di-commit)
├── notebook/              
│   └── prediksi.ipynb    # Main analysis
├── web/                   # Flask app
│   ├── templates/
│   ├── static/
│   ├── app.py
│   └── model.pkl         # Auto-generated
├── requirements.txt
└── README.md
```

---

## Tech Stack

**Data Science:** pandas, numpy, matplotlib, seaborn, scikit-learn, XGBoost

**Web:** Flask, HTML/CSS/JavaScript

---

## Pipeline

1. Load data (2 Excel files)
2. Data cleaning (handle missing, duplicates, outliers)
3. Feature engineering (extract location dari text)
4. EDA (visualisasi)
5. Train 3 models (Linear Regression, Random Forest, XGBoost)
6. Evaluation & model selection
7. Save model → Deploy Flask app

---

## Catatan

- **Dataset tidak disertakan** di repository (privacy & ukuran ~50MB+)
- **model.pkl** juga tidak di-commit (ukuran ~135MB)
- Repository ini showcase code & analisis, bukan untuk full reproduction
- Untuk lihat hasil analisis, cek notebook yang sudah ter-render di GitHub

---

## Limitasi & Future Work

**Limitasi:**
- Cuma Jakarta, belum kota lain
- Lokasi masih level kota (belum kelurahan)
- Error ±15-20% lumayan besar

**Next Steps:**
- Tambah fitur: jarak ke MRT, mall, sekolah
- Hyperparameter tuning
- Deploy ke cloud (Heroku/AWS)

---

## Contact

GitHub: [@fathiryasyaa](https://github.com/fathiryasyaa)




