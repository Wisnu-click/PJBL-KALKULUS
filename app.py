"""
=============================================================================
APLIKASI WEB FLASK: SISTEM OPTIMASI KALKULUS (app.py)
Projek Akhir Kalkulus Dasar
=============================================================================
Web server ini menghubungkan antarmuka website dengan engine kalkulus di kode.py
dan model dinamis di fungsi.py.

Menyediakan:
1. Halaman Web Interaktif (GET / & POST /): Form input dinamis,
   penjelasan langkah kalkulus, dan visualisasi grafik interaktif.
2. Endpoint REST API (POST /api/optimasi): Menerima payload JSON dan mengembalikan
   hasil komputasi kalkulus lengkap.
=============================================================================
"""

from flask import Flask, render_template, request, jsonify
# Mengimpor modul fungsi.py dan engine kalkulus kode.py
from fungsi import p as p_default_fn, C as C_default_fn, x
from kode import hitung_optimasi

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    """Halaman utama kalkulator optimasi website."""
    # Nilai default awal
    p_val = "1000 - 2*x"
    C_val = "x**2 + 100*x + 5000"
    hasil = None
    error = None

    if request.method == "POST":
        p_val = request.form.get("p_input", "").strip()
        C_val = request.form.get("C_input", "").strip()

        if not p_val or not C_val:
            error = "Fungsi harga p(x) dan biaya C(x) tidak boleh kosong!"
        else:
            hasil = hitung_optimasi(p_val, C_val, buat_grafik=True, simpan_file_grafik=True)
            if hasil.get("status") == "error":
                error = hasil.get("pesan")
    else:
        # Jalankan kalkulasi default saat halaman pertama kali dibuka
        hasil = hitung_optimasi(p_val, C_val, buat_grafik=True, simpan_file_grafik=True)

    return render_template(
        "index.html",
        p_val=p_val,
        C_val=C_val,
        hasil=hasil,
        error=error
    )


@app.route("/api/optimasi", methods=["POST"])
def api_optimasi():
    """
    Endpoint REST API Dinamis.
    Menerima JSON: { "p": "1000 - 2*x", "C": "x**2 + 100*x + 5000" }
    Mengembalikan JSON hasil kalkulus optimasi lengkap.
    """
    data = request.get_json(force=True, silent=True) or {}
    p_input = data.get("p")
    C_input = data.get("C")

    if not p_input or not C_input:
        return jsonify({
            "status": "error",
            "pesan": "Parameter 'p' dan 'C' wajib disertakan dalam request JSON!"
        }), 400

    hasil = hitung_optimasi(p_input, C_input, buat_grafik=True, simpan_file_grafik=True)
    return jsonify(hasil)


if __name__ == "__main__":
    print("\n=======================================================")
    print("  WEBSITE SISTEM OPTIMASI KALKULUS SEDANG BERJALAN")
    print("  Buka browser di: http://127.0.0.1:5000")
    print("=======================================================\n")
    app.run(host="127.0.0.1", port=5000, debug=False)
