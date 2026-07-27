# Data Folder

Dataset untuk training model.

## Files

- `DATA_RUMAH.xlsx` - Dataset utama
- `DATA_RUMAH_BARU.xlsx` - Dataset tambahan

## Notes

Files ini **tidak di-commit** ke GitHub karena:
- Ukuran besar
- Privacy
- Sudah di-exclude di `.gitignore`

## Struktur Data

Kalau mau run notebook sendiri, siapkan Excel dengan kolom:
- `HARGA` - Harga rumah (Rupiah)
- `NAMA RUMAH` - Deskripsi (untuk extract lokasi)
- `Luas_Bangunan` - m²
- `Luas_Tanah` - m²
- `Kamar_Tidur` - jumlah
- `Kamar_Mandi` - jumlah
- `Garasi` - jumlah

Simpan di folder ini dengan nama yang sama, terus run notebook.
