"""
model.py — Cek dan validasi file model.pkl yang sudah disimpan dari notebook prediksi.ipynb
Tidak perlu training ulang di sini. Jalankan file ini hanya untuk memastikan model.pkl valid.
Perintah: python model.py
"""

import pickle
import os

pkl_path = 'model.pkl'

if not os.path.exists(pkl_path):
    print('ERROR: model.pkl tidak ditemukan!')
    print('Langkah yang harus dilakukan:')
    print('  1. Buka notebook/prediksi.ipynb')
    print('  2. Jalankan semua cell dari atas sampai bawah')
    print('  3. Jalankan cell "Simpan Model ke File .pkl" (Section 11)')
    print('  4. File model.pkl akan otomatis tersimpan di folder web/')
else:
    with open(pkl_path, 'rb') as f:
        payload = pickle.load(f)

    print('model.pkl berhasil dimuat!')
    print(f'  Model       : {payload["nama_model"]}')
    print(f'  R² Score    : {payload["r2"]:.4f}')
    print(f'  MAE         : Rp {payload["mae"]:,.0f}')
    print(f'  Fitur       : {payload["fitur"]}')
    print(f'  Kota        : {list(payload["kota_mapping"].keys())}')
    print()
    print('Perbandingan semua model:')
    for nama, val in sorted(payload['evaluasi'].items(), key=lambda x: x[1]['r2'], reverse=True):
        terbaik = ' ← TERBAIK' if nama == payload['nama_model'] else ''
        print(f'  {nama:20s} | R²={val["r2"]:.4f} | MAE=Rp {val["mae"]:,.0f}{terbaik}')
    print()
    print('model.pkl siap dipakai. Jalankan: python app.py')
