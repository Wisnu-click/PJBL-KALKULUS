# 📊 Sistem Optimasi Biaya & Keuntungan Produksi (Kalkulus Diferensial)

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Flask Framework](https://img.shields.io/badge/Framework-Flask%203.x-green.svg)](https://flask.palletsprojects.com/)
[![SymPy](https://img.shields.io/badge/Math%20Engine-SymPy-orange.svg)](https://www.sympy.org/)
[![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)]()
[![Course](https://img.shields.io/badge/Project-Kalkulus%20Dasar-purple.svg)]()

> **Projek Akhir Mata Kuliah Kalkulus Dasar**  
> Program komputasi kalkulus diferensial yang dirancang secara **modular, dinamis, dan terintegrasi web** untuk memodelkan fungsi ekonomi, menentukan tingkat produksi optimal, serta memvalidasi keuntungan maksimum dan minimum menggunakan uji turunan pertama dan kedua.

---

## 📑 Daftar Isi
- [1. Latar Belakang & Landasan Teori](#1-latar-belakang--landasan-teori)
  - [A. Formulasi Matematika](#a-formulasi-matematika)
  - [B. Syarat Keuntungan Maksimum & Validasi Turunan](#b-syarat-keuntungan-maksimum--validasi-turunan)
  - [C. Keterangan Variabel](#c-keterangan-variabel)
  - [D. Syarat Ordo Fungsi](#d-syarat-ordo-fungsi)
- [2. Fitur Utama Projek](#2-fitur-utama-projek)
- [3. Struktur Direktori & Penjelasan Setiap File](#3-struktur-direktori--penjelasan-setiap-file)
- [4. Prasyarat Sistem](#4-prasyarat-sistem)
- [5. Tutorial Menjalankan Program (Running Guide)](#5-tutorial-menjalankan-program-running-guide)
  - [Langkah 1: Kloning Repositori](#langkah-1-kloning-repositori)
  - [Langkah 2: Menyiapkan Lingkungan Virtual (Opsional)](#langkah-2-menyiapkan-lingkungan-virtual-opsional)
  - [Langkah 3: Instalasi Dependensi](#langkah-3-instalasi-dependensi)
  - [Langkah 4A: Menjalankan Antarmuka Website (Rekomendasi)](#langkah-4a-menjalankan-antarmuka-website-rekomendasi)
  - [Langkah 4B: Menjalankan Versi Terminal (CLI Mode)](#langkah-4b-menjalankan-versi-terminal-cli-mode)
  - [Langkah 4C: Menggunakan REST API](#langkah-4c-menggunakan-rest-api)
- [6. Panduan Penulisan Rumus Matematika](#6-panduan-penulisan-rumus-matematika)
- [7. Contoh Kasus Studi Kalkulus](#7-contoh-kasus-studi-kalkulus)
- [8. Panduan Integrasi ke Framework Web Lain](#8-panduan-integrasi-ke-framework-web-lain)
- [9. Pengembang & Informasi Projek](#9-pengembang--informasi-projek)

---

## 1. Latar Belakang & Landasan Teori

Dalam ekonomi manajerial dan mikroekonomi, salah satu tujuan utama produsen adalah memaksimalkan keuntungan (*profit maximization*). Dengan memanfaatkan kalkulus diferensial, kita dapat menentukan tingkat kuantitas produksi ($x$) yang secara matematis menghasilkan laba tertinggi serta menghindari kerugian atau laba minimum.

### A. Formulasi Matematika

1. **Fungsi Total Pendapatan (*Total Revenue*)**:
   $$R(x) = p(x) \cdot x$$
   Pendapatan diperoleh dari hasil perkalian antara harga jual per unit $p(x)$ dengan kuantitas barang yang diproduksi dan terjual $x$.

2. **Fungsi Total Keuntungan (*Total Profit*)**:
   $$\pi(x) = R(x) - C(x)$$
   Keuntungan bersih merupakan selisih antara total pendapatan $R(x)$ dengan total biaya produksi $C(x)$.

---

### B. Syarat Keuntungan Maksimum & Validasi Turunan

Untuk mencari dan memvalidasi titik keuntungan maksimum, program menggunakan dua tahapan uji kalkulus:

#### 1. Uji Turunan Pertama (Syarat Stasioner)
Keuntungan optimal terjadi pada saat kemiringan (*slope*) garis singgung kurva laba sama dengan nol (titik kritis):
$$\pi'(x) = \frac{d\pi}{dx} = 0$$
Persamaan ini diselesaikan secara simbolik untuk memperoleh nilai-nilai kritis $x$ pembuat nol turunan pertama.

#### 2. Uji Turunan Kedua (Validasi Maksimal / Minimal)
Setiap nilai kritis $x$ kemudian disubstitusikan ke dalam fungsi turunan kedua $\pi''(x) = \frac{d^2\pi}{dx^2}$ untuk memvalidasi jenis kelengkungan kurva:

$$\pi''(x) = \frac{d^2\pi}{dx^2}$$

* **Jika $\frac{d^2\pi}{dx^2} < 0$**:  
  Kurva cekung ke bawah (*concave down*). Titik stasioner tersebut adalah titik puncak, sehingga termasuk ke dalam kategori **KEUNTUNGAN MAKSIMAL**.
* **Jika $\frac{d^2\pi}{dx^2} > 0$**:  
  Kurva cekung ke atas (*concave up*). Titik stasioner tersebut adalah titik lembah, sehingga termasuk ke dalam kategori **KEUNTUNGAN MINIMAL**.
* **Jika $\frac{d^2\pi}{dx^2} = 0$**:  
  Uji turunan kedua inkonklusif (merupakan kandidat titik belok / *inflection point*).

---

### C. Keterangan Variabel

| Simbol | Deskripsi Variabel | Satuan / Representasi |
| :---: | :--- | :--- |
| $x$ | Jumlah unit yang diproduksi dan dipasarkan | Unit barang ($x \ge 0$) |
| $p(x)$ | Fungsi harga jual per unit barang | Rupiah (Rp) / unit |
| $R(x)$ | Total pendapatan yang diperoleh perusahaan | Rupiah (Rp) |
| $C(x)$ | Total biaya yang dikeluarkan perusahaan | Rupiah (Rp) |
| $\pi(x)$ | Total keuntungan / laba bersih perusahaan | Rupiah (Rp) |

---

### D. Syarat Ordo Fungsi

> ⚠️ **Catatan Khusus**:  
> Pastikan ordo (derajat tertinggi) dari fungsi keuntungan $\pi(x)$ adalah **minimal dua (persamaan kuadrat) atau diatasnya ($\text{derajat} \ge 2$)**.  
> 
> **Alasan Matematis**: Jika fungsi keuntungan hanya berordo 1 (linier), maka turunan keduanya bernilai 0 konstan ($\frac{d^2\pi}{dx^2} = 0$), sehingga tidak memiliki titik belok atau titik ekstrem yang dapat diuji dengan uji turunan kedua. Program ini dilengkapi dengan validator ordo otomatis yang akan memberikan peringatan jika ordo $< 2$.

---

## 2. Fitur Utama Projek

* **Komputasi Simbolik Presisi**: Menggunakan library aljabar komputer SymPy untuk menghitung turunan pertama, turunan kedua, dan akar persamaan analitis secara eksak.
* **Arsitektur Modular & Dinamis**: Fungsi harga $p(x)$ dan biaya $C(x)$ didefinisikan dalam modul mandiri dan dapat diubah secara dinamis baik melalui kode, terminal CLI, maupun antarmuka website.
* **Parser Rumus Fleksibel**: Menerima berbagai gaya penulisan rumus matematika umum (seperti `2x` menjadi `2*x`, `x^2` menjadi `x**2`).
* **Visualisasi Kurva Otomatis**: Menghasilkan kurva grafis $R(x)$, $C(x)$, dan $\pi(x)$ dengan penanda titik optimum bintang emas (*gold star*) serta keterangan laba maksimal.
* **Grafik Base64 untuk Web**: Grafik di-encode langsung ke dalam string Base64 (`data:image/png;base64,...`) sehingga langsung tampil di browser tanpa membuat file cache sementara di server.
* **Tampilan LaTeX MathJax**: Seluruh rumus matematika pada antarmuka web ditampilkan dengan tipografi matematis akademik yang elegan menggunakan MathJax.
* **RESTful API Endpoint**: Dilengkapi rute API `POST /api/optimasi` berbasis JSON untuk memudahkan integrasi dengan aplikasi frontend eksternal (React, Vue, Flutter, dsb.).

---

## 3. Struktur Direktori & Penjelasan Setiap File

```
PROJEK AKHIR/
│
├── fungsi.py             # Modul definisi model fungsi p(x) & C(x), sanitasi rumus, & validasi ordo
├── kode.py               # Engine kalkulus diferensial terpisah (perhitungan, evaluasi, & grafik)
├── app.py                # Server web backend Flask & Endpoint REST API
├── requirements.txt      # Daftar pustaka Python yang diperlukan
├── .gitignore            # Berkas pengecualian Git (cache, pycache, venv)
├── README.md             # Dokumentasi lengkap projek (panduan ini)
├── Rumus.pdf             # Dokumen spesifikasi instruksi dan rumus tugas projek
├── grafik_optimasi.png   # File output gambar kurva kalkulus hasil render matplotlib
│
└── templates/
    └── index.html        # Antarmuka web interaktif (Bootstrap 5, MathJax LaTeX, & responsive UI)
```

### Rincian Peran Masing-Masing File:

1. **`fungsi.py`**:
   - Memisahkan definisi $p(x)$ dan $C(x)$ ke dalam modul tersendiri sesuai instruksi projek.
   - Menyediakan class `ModelFungsiDinamis` yang memungkinkan pengubahan formula $p(x)$ dan $C(x)$ kapan saja pada saat runtime.
   - Fungsi `bersihkan_rumus()` dan `parse_ke_simbolik()` untuk menstandarkan input teks matematika dari pengguna web.
   - Fungsi `validasi_ordo_keuntungan()` yang memastikan $\text{derajat}(\pi(x)) \ge 2$.
   - Koleksi preset `CONTOH_KASUS` kalkulus siap uji (Ordo 2 dan Ordo 3).

2. **`kode.py`**:
   - Berperan sebagai **Engine Kalkulus Independen**.
   - Menyediakan fungsi `hitung_optimasi(p_input, C_input, buat_grafik=True)` yang menerima input dinamis dan mengembalikan hasil analisis lengkap dalam bentuk Dictionary/JSON.
   - Fungsi `buat_grafik_base64()` yang menggambar kurva pada memory buffer dan mengonversinya ke format Base64 PNG.
   - Menyediakan antarmuka CLI terminal (`python kode.py`) jika program ingin dijalankan tanpa membuka browser.

3. **`app.py`**:
   - Server backend berbasis **Flask**.
   - Menghubungkan antarmuka web dengan engine `kode.py` dan modul `fungsi.py`.
   - Mengelola rute `GET /` (halaman kalkulator), `POST /` (pemrosesan form input dinamis), dan `POST /api/optimasi` (layanan API JSON).

4. **`templates/index.html`**:
   - Template frontend website berbasis **Bootstrap 5**.
   - Menampilkan formulir input interaktif, tombol preset studi kasus, kartu metrik nilai optimal, tabel tahapan kalkulus, dan kurva grafik dinamis.
   - Mengintegrasikan **MathJax 3** untuk merender persamaan matematika ke dalam format LaTeX yang rapi.

5. **`requirements.txt`**:
   - Berisi daftar paket eksternal Python yang wajib diinstal (`sympy`, `numpy`, `scipy`, `matplotlib`, `flask`).

---

## 4. Prasyarat Sistem

Sebelum menjalankan program, pastikan komputer Anda telah terpasang:
* **Python**: Versi 3.10 atau yang lebih baru (disarankan Python 3.11 s/d 3.14).
* **Pip**: Python package manager versi terbaru.
* **Web Browser**: Chrome, Edge, Firefox, atau Safari untuk membuka mode antarmuka web.

---

## 5. Tutorial Menjalankan Program (Running Guide)

### Langkah 1: Kloning Repositori
Buka terminal (Command Prompt / PowerShell / Git Bash / Terminal macOS/Linux) dan jalankan:
```bash
git clone https://github.com/username/projek-kalkulus-optimasi.git
cd projek-kalkulus-optimasi
```
*(Sesuaikan URL dengan link repositori GitHub Anda)*

---

### Langkah 2: Menyiapkan Lingkungan Virtual (Opsional)
Disarankan menggunakan *virtual environment* agar paket dependensi tidak bercampur dengan sistem global:

* **Windows (PowerShell)**:
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
* **macOS / Linux**:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

---

### Langkah 3: Instalasi Dependensi
Instal seluruh paket pendukung yang tercantum di `requirements.txt`:
```bash
pip install -r requirements.txt
```

---

### Langkah 4A: Menjalankan Antarmuka Website (Rekomendasi)
Untuk menjalankan mode antarmuka website yang interaktif:

```bash
python app.py
```

Setelah server aktif, terminal akan menampilkan pesan:
```
=======================================================
  WEBSITE SISTEM OPTIMASI KALKULUS SEDANG BERJALAN
  Buka browser di: http://127.0.0.1:5000
=======================================================
```

1. Buka browser favorit Anda, lalu ketik alamat:
   **[http://127.0.0.1:5000](http://127.0.0.1:5000)** atau **[http://localhost:5000](http://localhost:5000)**.
2. Masukkan rumus harga per unit $p(x)$ dan total biaya $C(x)$ pada kolom yang tersedia, atau klik salah satu tombol **Preset Contoh Kasus**.
3. Klik tombol **🚀 Hitung & Optimasi Kalkulus**.
4. Website akan secara otomatis menampilkan:
   - Kartu rekomendasi produksi optimal ($x^* $, laba maksimal, pendapatan, biaya).
   - Visualisasi kurva kalkulus.
   - Langkah demi langkah turunan pertama dan uji turunan kedua dalam notasi LaTeX matematika.

---

### Langkah 4B: Menjalankan Versi Terminal (CLI Mode)
Jika Anda ingin menjalankan program langsung dari terminal konsol:

```bash
python kode.py
```

Pilih opsi menu:
* **[1]**: Menjalankan kalkulus untuk fungsi default dari `fungsi.py` (otomatis cetak dan membuka jendela grafik kurva).
* **[2]**: Mengetikkan rumus dinamis $p(x)$ dan $C(x)$ secara mandiri (otomatis cetak dan membuka jendela grafik kurva).
* **[3]**: Keluar dari program.

---

### Langkah 4C: Menggunakan REST API
Jika Anda mengembangkan frontend terpisah (React, Next.js, Vue, mobile app), Anda dapat memanggil endpoint backend yang sudah disediakan:

* **Endpoint**: `POST /api/optimasi`
* **Content-Type**: `application/json`
* **Payload Contoh**:
  ```json
  {
    "p": "1000 - 2*x",
    "C": "x**2 + 100*x + 5000"
  }
  ```

**Uji Menggunakan cURL**:
```bash
curl -X POST http://127.0.0.1:5000/api/optimasi \
     -H "Content-Type: application/json" \
     -d "{\"p\": \"1000 - 2*x\", \"C\": \"x**2 + 100*x + 5000\"}"
```

**Contoh Format Respons JSON**:
```json
{
  "status": "success",
  "ordo": { "derajat": 2, "valid": true },
  "turunan_pertama": {
    "expr_str": "900 - 6*x",
    "persamaan": "900 - 6*x = 0",
    "titik_kritis": ["150"]
  },
  "turunan_kedua": {
    "expr_str": "-6",
    "evaluasi_titik": [
      {
        "kategori": "KEUNTUNGAN MAKSIMAL",
        "turunan_kedua_val": -6.0,
        "x_val": 150.0
      }
    ]
  },
  "hasil_optimal": {
    "x": 150.0,
    "harga_per_unit": 700.0,
    "total_pendapatan": 105000.0,
    "total_biaya": 42500.0,
    "keuntungan_maksimal": 62500.0,
    "turunan_kedua": -6.0
  },
  "grafik_base64": "data:image/png;base64,iVBORw0KGgo..."
}
```

---

## 6. Panduan Penulisan Rumus Matematika

Program dilengkapi parser cerdas yang menerima berbagai format penulisan aljabar:

| Operasi Matematika | Penulisan yang Didukung | Contoh Input | Interpretasi Program |
| :--- | :---: | :--- | :--- |
| **Penjumlahan & Pengurangan** | `+`, `-` | `1000 - 2*x` | $1000 - 2x$ |
| **Perkalian Simbolik** | `*` | `3 * x` | $3 \cdot x$ |
| **Perkalian Implisit** | Langsung angka & huruf | `2x`, `0.5x` | $2 \cdot x$, $0.5 \cdot x$ |
| **Perpangkatan** | `**` atau `^` | `x**2` atau `x^2` | $x^2$ |
| **Kurung & Kelompok Operasi** | `( )` | `0.5*(x - 10)^2` | $0.5(x - 10)^2$ |
| **Pecahan** | `/` | `x/2` atau `(1/3)*x^3` | $\frac{1}{2}x$ atau $\frac{1}{3}x^3$ |

---

## 7. Contoh Kasus Studi Kalkulus

Untuk keperluan demonstrasi dan pengujian akademik, program menyertakan beberapa preset studi kasus:

### Kasus 1: Model Kuadrat Standar (Ordo 2)
* **Fungsi Harga**: $p(x) = 1000 - 2x$
* **Fungsi Biaya**: $C(x) = x^2 + 100x + 5000$
* **Formulasi Laba**: $\pi(x) = -3x^2 + 900x - 5000$ ($\text{Ordo } 2$)
* **Turunan Pertama**: $\pi'(x) = 900 - 6x = 0 \implies x = 150$ unit
* **Turunan Kedua**: $\pi''(150) = -6 < 0 \implies$ **Terbukti Keuntungan Maksimal**
* **Hasil Optimum**: $x^* = 150$ unit, $p = \text{Rp } 700$, $\pi^* = \text{Rp } 62.500$.

### Kasus 2: Model Biaya Kubik (Ordo 3 - Menampilkan Titik Min & Maks)
* **Fungsi Harga**: $p(x) = 1500 - 2x$
* **Fungsi Biaya**: $C(x) = x^3 - 62x^2 + 2400x + 2000$
* **Formulasi Laba**: $\pi(x) = -x^3 + 60x^2 - 900x - 2000$ ($\text{Ordo } 3$)
* **Turunan Pertama**: $\pi'(x) = -3x^2 + 120x - 900 = 0 \implies x_1 = 10$ dan $x_2 = 30$
* **Turunan Kedua**: $\pi''(x) = 120 - 6x$
  * Di $x = 10$: $\pi''(10) = +60 > 0 \implies$ **Keuntungan Minimal** (Lembah)
  * Di $x = 30$: $\pi''(30) = -60 < 0 \implies$ **Keuntungan Maksimal** (Puncak)
* Kasus ini secara nyata mendemonstrasikan **kedua kondisi uji turunan kedua** sesuai spesifikasi tugas.

---

## 8. Panduan Integrasi ke Framework Web Lain

Jika Anda ingin mengintegrasikan modul kalkulus ini ke framework Python lain (seperti **FastAPI** atau **Django**), cukup impor fungsi `hitung_optimasi` dari `kode.py`:

```python
from kode import hitung_optimasi

# Panggil fungsi dengan rumus dinamis dari request body
hasil = hitung_optimasi(
    p_input="1500 - 3*x",
    C_input="2*x**2 + 50*x + 1000",
    buat_grafik=True
)

if hasil["status"] == "success":
    titik_opt = hasil["hasil_optimal"]
    print(f"Produksi Optimal: {titik_opt['x']} unit")
    print(f"Laba Maksimal: Rp {titik_opt['keuntungan_maksimal']}")
    # String gambar grafik untuk frontend web:
    gambar_img_tag = f"<img src='{hasil['grafik_base64']}'>"
```

---

## 9. Pengembang & Informasi Projek

* **Mata Kuliah**: Kalkulus Dasar
* **Fakultas / Program Studi**: Sains & Teknologi / Teknik / Ilmu Komputer
* **Topik Utama**: Aplikasi Turunan Pertama dan Kedua dalam Optimasi Biaya dan Keuntungan Produksi
* **Lisensi**: Proyek ini dibuat untuk keperluan akademik dan edukasi. Terbuka untuk dikembangkan lebih lanjut.
