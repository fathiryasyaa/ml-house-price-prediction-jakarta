# Jupyter Notebook - Analisis Prediksi Harga Rumah

Notebook ini full pipeline analisis data science untuk prediksi harga rumah Jakarta.

## Isi Notebook

Ada 13 section dari data loading sampai kesimpulan:

0. **Intro** - Problem statement & tujuan
1. **Import Library** - Load dependencies
2. **Load Data** - Merge 2 Excel files
3. **Profiling** - Cek struktur data
4. **Cleaning** - Handle missing, duplicates, outliers, feature engineering
5. **EDA** - Visualisasi
6. **Prep Modeling** - Train/test split, log transform
7. **Training** - Train 3 models
8. **Compare Models** - Pilih yang terbaik
9. **Feature Importance** - Fitur mana yang penting
10. **Residual Analysis** - Cek performa model
11. **Insights** - Business recommendations
12. **Save Model** - Export model.pkl untuk web app
13. **Kesimpulan** - Summary & future work

## Cara Pakai

```bash
# Install dependencies dulu
pip install -r ../requirements.txt

# Start Jupyter
jupyter notebook

# Buka prediksi.ipynb
# Run semua cell (Cell > Run All)
# PENTING: Harus run sampai Section 12 buat generate model.pkl
```

---

## Yang Oke dari Notebook Ini

**Data Cleaning:**
- Handle 786 duplicate rows
- Fill missing pakai median (lebih robust)
- Outlier removal pakai 3× IQR (ga terlalu agresif)
- Extract lokasi dari text pakai regex
- Convert Garasi jadi binary (0/1)

**Modeling:**
- Compare 3 models: Linear Regression, Random Forest, XGBoost
- Random Forest menang (R² 0.77)

**Analysis:**
- Correlation heatmap
- Feature importance
- Residual plot buat cek bias
- Business recommendations

---

## Output yang Dihasilkan

**Visualisasi:**
- Distribusi fitur (histogram, pie chart)
- Harga per kota (bar, boxplot)
- Heatmap korelasi
- Feature importance chart
- Residual & predicted vs actual plot
- Model comparison

**Model File:**
- `../web/model.pkl` (~135MB) - Trained Random Forest

---

## Troubleshooting

**Error: File not found**  
→ Pastikan Excel files ada di `../data/`

**Error: Module not found**  
→ `pip install -r ../requirements.txt`

**Notebook lambat**  
→ Reduce n_estimators di RF/XGBoost atau skip visualisasi

---

## Notes

- Run cells sequential, jangan skip
- Runtime sekitar 3-5 menit
- Memory usage 1-2 GB
- Outputs harus visible buat portfolio

---

Related files:
- `../web/app.py` - Flask app yang load model.pkl
- `../README.md` - Project overview
