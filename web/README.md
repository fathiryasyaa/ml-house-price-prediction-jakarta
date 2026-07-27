# Web App - Prediksi Harga Rumah

Flask web app untuk prediksi harga rumah real-time.

## Quick Start

### 1. Generate Model
Sebelum run web app, harus ada `model.pkl`:
```bash
# Buka notebook/prediksi.ipynb
# Run semua cell sampai Section 12
# File model.pkl otomatis kesimpan di folder web/
```

### 2. Install & Run
```bash
pip install -r requirements.txt
python app.py
# Buka: http://127.0.0.1:5000
```

---

## File Structure

```
web/
├── templates/
│   └── index.html     # Form input
├── static/
│   └── style.css      # Dark theme
├── app.py            # Flask backend
├── model.py          # Validation script
├── model.pkl         # Model (auto-generated)
└── requirements.txt
```

---

## Features

- Form input: Luas, Kamar, Garasi, Kota
- Real-time prediction (AJAX, no reload)
- Hasil dalam format Miliar
- Tabel compare 3 models
- Dark theme dengan gold accent

---

## API

### `POST /predict`

**Request:**
```json
{
  "luas_bangunan": 200,
  "luas_tanah": 150,
  "kamar_tidur": 3,
  "kamar_mandi": 2,
  "garasi": 1,
  "kota": "Jakarta Selatan"
}
```

**Response:**
```json
{
  "harga": 4500000000,
  "harga_miliar": "Rp 4.50 Miliar",
  "model": "Random Forest",
  "r2": 0.7698
}
```

---

## Troubleshooting

**Error: model.pkl not found**  
→ Run notebook Section 12 dulu

**Port 5000 sudah dipakai**  
→ Ganti port di `app.py`: `app.run(port=5001)`

---

## Notes

- model.pkl ukuran ~135MB, ga di-commit ke GitHub
- Ini demo app, belum production-ready
- Untuk production: pakai Gunicorn, set debug=False
