"""
app.py — Backend Flask untuk web prediksi harga rumah
Jalankan dengan: python app.py
Pastikan model.pkl sudah ada (jalankan model.py terlebih dahulu)
"""

import pickle
import numpy as np
import pandas as pd
import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Load model dan metadata saat aplikasi pertama kali dijalankan
# Gunakan path absolut untuk menghindari masalah working directory
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')

if not os.path.exists(model_path):
    raise FileNotFoundError(
        f'ERROR: model.pkl tidak ditemukan di {model_path}\n'
        'Jalankan Section 11 di notebook/prediksi.ipynb terlebih dahulu!'
    )

print(f'Loading model dari: {model_path}')
with open(model_path, 'rb') as f:
    payload = pickle.load(f)
print(f'Model berhasil dimuat: {payload["nama_model"]} (R²={payload["r2"]:.4f})')

model        = payload['model']
nama_model   = payload['nama_model']
r2           = payload['r2']
mae          = payload['mae']
fitur        = payload['fitur']
kota_mapping = payload['kota_mapping']
kota_list    = payload['kota_list']
evaluasi     = payload['evaluasi']


@app.route('/')
def index():
    """Halaman utama — tampilkan form prediksi."""
    kota_options = sorted(kota_mapping.keys())
    return render_template('index.html',
                           kota_options=kota_options,
                           nama_model=nama_model,
                           r2=round(r2, 4),
                           mae=mae,
                           evaluasi=evaluasi)


@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint prediksi — terima data form, kembalikan JSON hasil prediksi."""
    try:
        luas_bangunan = float(request.form['luas_bangunan'])
        luas_tanah    = float(request.form['luas_tanah'])
        kamar_tidur   = int(request.form['kamar_tidur'])
        kamar_mandi   = int(request.form['kamar_mandi'])
        garasi        = int(request.form['garasi'])          # 1 atau 0
        kota          = request.form['kota']
        kota_enc      = kota_mapping.get(kota, kota_mapping.get('Lainnya', 0))

        # Validasi input dasar
        if luas_bangunan <= 0 or luas_tanah <= 0:
            return jsonify({'error': 'Luas bangunan dan luas tanah harus lebih dari 0'}), 400

        input_df = pd.DataFrame([{
            'Luas_Bangunan': luas_bangunan,
            'Luas_Tanah'   : luas_tanah,
            'Kamar_Tidur'  : kamar_tidur,
            'Kamar_Mandi'  : kamar_mandi,
            'Garasi'       : garasi,
            'Kota_encoded' : kota_enc
        }])

        harga_log  = model.predict(input_df)
        harga_pred = float(np.expm1(harga_log)[0])

        return jsonify({
            'harga'       : harga_pred,
            'harga_format': f'Rp {harga_pred:,.0f}',
            'harga_miliar': f'Rp {harga_pred/1e9:.2f} Miliar',
            'model'       : nama_model,
            'r2'          : round(r2, 4)
        })

    except (ValueError, KeyError) as e:
        return jsonify({'error': f'Input tidak valid: {str(e)}'}), 400


if __name__ == '__main__':
    app.run(debug=True)
