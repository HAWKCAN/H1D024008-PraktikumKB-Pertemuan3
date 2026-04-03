# Tugas Praktikum Kecerdasan Buatan - Fuzzy Logic
**Nama:** Fariz
**Semester:** 4
**Pertemuan:** 3

---

## Apa itu Fuzzy Logic?
Fuzzy Logic adalah metode pengambilan keputusan yang meniru cara berpikir manusia. Berbeda dengan logika biasa yang hanya mengenal benar/salah (0 atau 1), fuzzy logic memungkinkan nilai di antaranya — misalnya "cukup panas", "agak mahal", atau "lumayan memuaskan". Metode yang digunakan adalah **Mamdani**, salah satu metode inferensi fuzzy yang paling umum dipakai.

---

## Studi Kasus 1: Penentuan Stok Makanan

### Deskripsi
Sistem ini bertujuan menentukan jumlah stok makanan yang perlu disiapkan berdasarkan kondisi penjualan dan keuangan. Dengan memasukkan data barang terjual, permintaan pasar, harga per item, dan profit, sistem akan merekomendasikan jumlah stok yang optimal.

### Variabel Input
| Variabel | Range | Kategori |
|----------|-------|----------|
| Barang Terjual | 0 - 100 | Rendah, Sedang, Tinggi |
| Permintaan | 0 - 300 | Rendah, Sedang, Tinggi |
| Harga Per Item | 0 - 100.000 | Murah, Sedang, Mahal |
| Profit | 0 - 40.000.000 | Rendah, Sedang, Tinggi |

### Variabel Output
| Variabel | Range | Kategori |
|----------|-------|----------|
| Stok Makanan | 0 - 1000 | Sedang, Banyak |

### Rule yang Digunakan
| No | Barang Terjual | Permintaan | Harga | Profit | Stok |
|----|---------------|------------|-------|--------|------|
| 1 | Tinggi | Tinggi | Murah | Tinggi | Banyak |
| 2 | Tinggi | Tinggi | Murah | Sedang | Sedang |
| 3 | Tinggi | Sedang | Murah | Sedang | Sedang |
| 4 | Sedang | Tinggi | Murah | Sedang | Sedang |
| 5 | Sedang | Tinggi | Murah | Tinggi | Banyak |
| 6 | Rendah | Rendah | Sedang | Sedang | Sedang |

### Contoh Pengujian
- **Input:** Barang Terjual=80, Permintaan=255, Harga=25.000, Profit=3.500.000
- **Output:** Stok Makanan = **500 (Sedang)**
- **Kesimpulan:** Dengan tingkat penjualan tinggi dan permintaan tinggi namun profit masih rendah, sistem merekomendasikan stok dalam jumlah sedang.

---

## Studi Kasus 2: Tingkat Kepuasan Pelayanan Publik

### Deskripsi
Sistem ini mengukur tingkat kepuasan masyarakat terhadap pelayanan publik berdasarkan beberapa aspek penilaian. Output yang dihasilkan berupa nilai kepuasan yang dapat dijadikan acuan evaluasi kualitas pelayanan.

### Variabel Input
| Variabel | Range | Kategori |
|----------|-------|----------|
| Kejelasan Informasi | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Kejelasan Persyaratan | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Kemampuan Petugas | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |
| Ketersediaan Sarpras | 0 - 100 | Tidak Memuaskan, Cukup Memuaskan, Memuaskan |

### Variabel Output
| Variabel | Range | Kategori |
|----------|-------|----------|
| Kepuasan Pelayanan | 0 - 400 | Tidak, Kurang, Cukup, Memuaskan, Sangat Memuaskan |

### Membership Function Input
Semua variabel input menggunakan fungsi segitiga (trimf):
- **Tidak Memuaskan** : [0, 0, 75]
- **Cukup Memuaskan** : [60, 75, 90]
- **Memuaskan**       : [75, 100, 100]

### Membership Function Output
- **Tidak Memuaskan**  : [0, 0, 75]
- **Kurang Memuaskan** : [50, 75, 150]
- **Cukup Memuaskan**  : [100, 175, 250]
- **Memuaskan**        : [250, 275, 350]
- **Sangat Memuaskan** : [325, 400, 400]

### Rule yang Digunakan (13 Rule)
| No | Info | Syarat | Petugas | Sarpras | Output |
|----|------|--------|---------|---------|--------|
| 1 | Tidak | Tidak | Tidak | Tidak | Tidak Memuaskan |
| 2 | Tidak | Tidak | Tidak | Cukup | Tidak Memuaskan |
| 3 | Tidak | Tidak | Tidak | Memuaskan | Tidak Memuaskan |
| 4 | Tidak | Tidak | Cukup | Tidak | Tidak Memuaskan |
| 5 | Tidak | Tidak | Cukup | Cukup | Tidak Memuaskan |
| 6 | Tidak | Tidak | Cukup | Memuaskan | Cukup Memuaskan |
| 7 | Tidak | Tidak | Memuaskan | Tidak | Tidak Memuaskan |
| 8 | Tidak | Tidak | Memuaskan | Cukup | Cukup Memuaskan |
| 9 | Tidak | Tidak | Memuaskan | Memuaskan | Cukup Memuaskan |
| 10 | Cukup | Cukup | Cukup | Memuaskan | Memuaskan |
| 11 | Cukup | Cukup | Memuaskan | Memuaskan | Memuaskan |
| 12 | Cukup | Memuaskan | Memuaskan | Memuaskan | Sangat Memuaskan |
| 13 | Memuaskan | Memuaskan | Memuaskan | Memuaskan | Sangat Memuaskan |

### Contoh Pengujian
- **Input:** Kejelasan Info=80, Kejelasan Syarat=60, Kemampuan Petugas=50, Sarpras=90
- **Output:** Tingkat Kepuasan Pelayanan = **(dalam proses perbaikan)*

---

## Cara Menjalankan

### Install Dependensi
```bash
sudo pacman -S python python-numpy python-matplotlib
pip install scikit-fuzzy --break-system-packages
```

### Jalankan Program
```bash
# Studi Kasus 1 - Stok Makanan
python Tugas-Fuzzy2.py

# Studi Kasus 2 - Kepuasan Pelayanan
python Tugas-Fuzzy3.py
```

---

## Catatan
- Library `scikit-fuzzy` belum sepenuhnya kompatibel dengan Python 3.14, perlu patch manual pada file `__init__.py`
- Pastikan step pada `np.arange` tidak terlalu kecil untuk variabel dengan range besar (seperti profit) agar tidak lag saat render grafik
