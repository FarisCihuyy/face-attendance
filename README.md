# Face Recognition Attendance System

Sistem absensi otomatis menggunakan teknologi face recognition yang dibangun dengan Python dan OpenCV.

## Requirements

- Python 3.10
- OpenCV
- face_recognition
- numpy
- pandas
- cmake
- dlib

## Instalasi

1. Clone repository ini
```bash
git clone https://github.com/FarisCihuyy/face-attendance
cd face-attendace
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Install dlib (diperlukan untuk face_recognition)
```bash
# Untuk Windows
pip install dlib

# Untuk Linux/Mac
sudo apt-get install cmake
pip install dlib
```

## Cara Penggunaan

```bash
python app.py
```
- Masukkan nama 
- Pilih menu
- tekan q/esc untuk keluar
- tekan space untuk mengambil data wajah

## Format Attendance Log

File `attendance.csv` berisi:
```
Name,Time,Date
Risky,14:30:25,2024-01-15
```

## Tips

- Gunakan foto dengan pencahayaan yang baik untuk dataset
- Ambil foto dari berbagai sudut untuk akurasi lebih baik
- Minimal 5-10 foto per orang direkomendasikan
- Pastikan wajah terlihat jelas tanpa obstruksi

## Troubleshooting

**Error: No faces detected**
- Pastikan pencahayaan cukup
- Posisikan wajah menghadap kamera
- Periksa kamera berfungsi dengan baik

**Error: dlib installation failed**
- Install cmake terlebih dahulu
- Untuk Windows, gunakan pre-built wheel

**Low accuracy**
- Tambah lebih banyak foto di dataset
- Pastikan kualitas foto baik
- Re-encode faces setelah update dataset

## Author

FarisCihuyy

## License

MIT License
