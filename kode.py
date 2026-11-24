"""
=============================================================================
PROGRAM UTAMA: ENGINE OPTIMASI BIAYA & KEUNTUNGAN KALKULUS (kode.py)
Projek Akhir Kalkulus Dasar
=============================================================================
File ini bertindak sebagai Calculus Engine yang DINAMIS:
1. Dapat diimpor oleh aplikasi Web (Flask / FastAPI / Django / Streamlit)
   melalui fungsi `hitung_optimasi(p_input, C_input)`.
2. Menghasilkan output terstruktur (Dictionary / JSON ready) lengkap dengan
   langkah matematis, format LaTeX, verifikasi turunan kedua, dan data grafik web.
3. Dapat juga dijalankan langsung melalui terminal CLI (python kode.py).
=============================================================================
"""

import sys
import os
import io
import base64
import sympy as sp
import numpy as np

# Mengimpor modul fungsi dinamis
from fungsi import (
    x,
    p as p_default,
    C as C_default,
    ModelFungsiDinamis,
    validasi_ordo_keuntungan,
    parse_ke_simbolik,
    CONTOH_KASUS,
    atur_fungsi_global
)


def format_rupiah(nilai):
    """Memformat angka ke format mata uang Rupiah / ribuan yang rapi."""
    try:
        val_float = float(nilai)
        if val_float.is_integer():
            return f"{int(val_float):,}".replace(",", ".")
        return f"{val_float:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except Exception:
        return str(nilai)


def buat_grafik_base64(R_expr, C_expr, pi_expr, evaluasi_titik, optimum):
    """
    Menghasilkan gambar kurva grafik kalkulus dalam format Base64 PNG.
    Sangat cocok untuk website karena bisa langsung disisipkan ke tag <img>:
    <img src="data:image/png;base64,...">
    """
    try:
        import matplotlib
        matplotlib.use('Agg')  # Mode headless: aman untuk server web tanpa display desktop
        import matplotlib.pyplot as plt

        x_opt = optimum["x"] if optimum else 50
        x_max_plot = max(x_opt * 1.8, 40)
        x_vals = np.linspace(0, x_max_plot, 300)

        r_func = sp.lambdify(x, R_expr, 'numpy')
        c_func = sp.lambdify(x, C_expr, 'numpy')
        pi_func = sp.lambdify(x, pi_expr, 'numpy')

        r_vals = r_func(x_vals)
        c_vals = c_func(x_vals)
        pi_vals = pi_func(x_vals)

        fig, ax = plt.subplots(figsize=(9, 5), dpi=120)
        ax.plot(x_vals, r_vals, label='R(x) Total Pendapatan', color='#0d6efd', linewidth=2.2)
        ax.plot(x_vals, c_vals, label='C(x) Total Biaya', color='#dc3545', linewidth=2.2, linestyle='--')
        ax.plot(x_vals, pi_vals, label='π(x) Total Keuntungan', color='#198754', linewidth=2.5)

        ax.axhline(0, color='gray', linestyle=':', linewidth=1)

        for item in evaluasi_titik:
            x_k = item["x_val"]
            pi_k = item["pi_val"]
            if 0 <= x_k <= x_max_plot:
                if "MAKSIMAL" in item["kategori"]:
                    ax.scatter([x_k], [pi_k], color='#ffc107', edgecolor='#000', s=160, zorder=5, marker='*')
                    ax.axvline(x_k, color='#198754', linestyle=':', alpha=0.7)
                    ax.annotate(
                        f"Maksimum:\nx={x_k:.1f}\nπ=Rp {format_rupiah(pi_k)}",
                        xy=(x_k, pi_k),
                        xytext=(x_k, pi_k + (abs(pi_k) * 0.18 if pi_k != 0 else 1000)),
                        arrowprops=dict(facecolor='black', shrink=0.08, width=1, headwidth=5),
                        ha='center',
                        fontsize=8.5,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#d1e7dd", ec="#198754", lw=1)
                    )
                elif "MINIMAL" in item["kategori"]:
                    ax.scatter([x_k], [pi_k], color='#dc3545', edgecolor='#000', s=90, zorder=5, marker='v')
                    ax.annotate(
                        f"Minimum:\nx={x_k:.1f}\nπ=Rp {format_rupiah(pi_k)}",
                        xy=(x_k, pi_k),
                        xytext=(x_k, pi_k - (abs(pi_k) * 0.18 if pi_k != 0 else 1000)),
                        arrowprops=dict(facecolor='red', shrink=0.08, width=1, headwidth=5),
                        ha='center',
                        fontsize=8.5,
                        bbox=dict(boxstyle="round,pad=0.3", fc="#f8d7da", ec="#dc3545", lw=1)
                    )

        ax.set_title('Kurva Kalkulus: Pendapatan, Biaya, dan Keuntungan', fontsize=12, fontweight='bold', pad=12)
        ax.set_xlabel('Jumlah Unit Produksi (x)', fontsize=10)
        ax.set_ylabel('Nilai Finansial (Rp)', fontsize=10)
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.legend(loc='best', frameon=True)
        fig.tight_layout()

        # Simpan ke buffer memory dan encode ke base64
        buf = io.BytesIO()
        fig.savefig(buf, format='png')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
        plt.close(fig)
        return f"data:image/png;base64,{img_base64}"
    except Exception as e:
        print(f"[Peringatan Gambar]: Gagal generate grafik base64: {e}")
        return None


def hitung_optimasi(p_input=None, C_input=None, buat_grafik=True) -> dict:
    """
    FUNGSI INTI DINAMIS (Web & Backend Ready):
    Menerima fungsi p(x) dan C(x) baik berupa string rumus (dari form web)
    maupun ekspresi kalkulus, dan mengembalikan hasil analisis lengkap dalam bentuk dict.

    Parameter:
    - p_input: str / sympy expr / None (jika None, memakai default dari fungsi.py)
    - C_input: str / sympy expr / None (jika None, memakai default dari fungsi.py)
    - buat_grafik: bool (apakah menghasilkan data & gambar base64 grafik)

    Return:
    - dictionary berisi seluruh tahapan kalkulus, status, ordo, turunan pertama,
      turunan kedua, titik kritis, kesimpulan optimal, dan visualisasi grafik.
    """
    try:
        # Inisialisasi model dinamis
        if p_input is None or C_input is None:
            model = ModelFungsiDinamis(p_default(x), C_default(x))
        else:
            model = ModelFungsiDinamis(p_input, C_input)

        p_expr = sp.simplify(model.p_expr)
        C_expr = sp.simplify(model.C_expr)

        # 1. Formulasi Pendapatan R(x) = p(x) * x
        R_expr = sp.expand(p_expr * x)

        # 2. Formulasi Keuntungan pi(x) = R(x) - C(x)
        pi_expr = sp.expand(R_expr - C_expr)

        # 3. Validasi Ordo Fungsi (ordo >= 2)
        is_valid_ordo, ordo_pi, pesan_ordo = validasi_ordo_keuntungan(pi_expr, x)
        if not is_valid_ordo:
            return {
                "status": "error",
                "pesan": pesan_ordo,
                "ordo": ordo_pi,
                "formulasi": {
                    "p_str": str(p_expr),
                    "C_str": str(C_expr),
                    "R_str": str(R_expr),
                    "pi_str": str(pi_expr),
                }
            }

        # 4. Syarat Keuntungan Maksimum: Turunan Pertama pi'(x) = 0
        pi_prime = sp.diff(pi_expr, x)
        titik_kritis_raw = sp.solve(pi_prime, x)

        titik_kritis_real = []
        for tk in titik_kritis_raw:
            if tk.is_real or (hasattr(tk, 'as_real_imag') and tk.as_real_imag()[1] == 0):
                titik_kritis_real.append(tk)

        if not titik_kritis_real:
            return {
                "status": "error",
                "pesan": "Tidak ditemukan titik kritis riil pada fungsi keuntungan ini.",
                "ordo": ordo_pi,
                "formulasi": {
                    "p_str": str(p_expr),
                    "C_str": str(C_expr),
                    "R_str": str(R_expr),
                    "pi_str": str(pi_expr),
                }
            }

        # 5. Uji Turunan Kedua: pi''(x) = d^2(pi)/dx^2
        pi_double_prime = sp.diff(pi_prime, x)

        evaluasi_titik = []
        titik_maksimum = None
        keuntungan_maks = -float('inf')

        for idx, tk in enumerate(titik_kritis_real, 1):
            tk_float = float(tk.evalf())
            d2_val = pi_double_prime.subs(x, tk)
            d2_float = float(d2_val.evalf())

            p_val = float(p_expr.subs(x, tk).evalf())
            R_val = float(R_expr.subs(x, tk).evalf())
            C_val = float(C_expr.subs(x, tk).evalf())
            pi_val = float(pi_expr.subs(x, tk).evalf())

            if d2_float < 0:
                kategori = "KEUNTUNGAN MAKSIMAL"
                penjelasan = "Turunan kedua < 0 (Kurva cekung ke bawah / Concave Down)"
                if tk_float > 0 and pi_val > keuntungan_maks:
                    keuntungan_maks = pi_val
                    titik_maksimum = {
                        "x": tk_float,
                        "x_exact": str(tk),
                        "harga_per_unit": p_val,
                        "total_pendapatan": R_val,
                        "total_biaya": C_val,
                        "keuntungan_maksimal": pi_val,
                        "turunan_kedua": d2_float,
                    }
            elif d2_float > 0:
                kategori = "KEUNTUNGAN MINIMAL"
                penjelasan = "Turunan kedua > 0 (Kurva cekung ke atas / Concave Up)"
            else:
                kategori = "INKONKLUSIF (Titik Belok)"
                penjelasan = "Turunan kedua = 0 (Uji inkonklusif)"

            evaluasi_titik.append({
                "no": idx,
                "titik_kritis_str": str(tk),
                "x_val": tk_float,
                "turunan_kedua_val": d2_float,
                "kategori": kategori,
                "penjelasan": penjelasan,
                "p_val": p_val,
                "R_val": R_val,
                "C_val": C_val,
                "pi_val": pi_val,
            })

        # 6. Data Titik Grafik untuk Frontend Web (Chart.js / Plotly)
        data_grafik = None
        grafik_base64 = None
        if buat_grafik and titik_maksimum:
            grafik_base64 = buat_grafik_base64(R_expr, C_expr, pi_expr, evaluasi_titik, titik_maksimum)

            x_max_plot = max(titik_maksimum["x"] * 1.8, 40)
            sample_x = np.linspace(0, x_max_plot, 60).tolist()
            r_fn = sp.lambdify(x, R_expr, 'numpy')
            c_fn = sp.lambdify(x, C_expr, 'numpy')
            pi_fn = sp.lambdify(x, pi_expr, 'numpy')

            data_grafik = {
                "x": [round(val, 2) for val in sample_x],
                "R": [round(float(r_fn(val)), 2) for val in sample_x],
                "C": [round(float(c_fn(val)), 2) for val in sample_x],
                "pi": [round(float(pi_fn(val)), 2) for val in sample_x],
            }

        return {
            "status": "success",
            "pesan": "Kalkulus optimasi berhasil dihitung secara sempurna.",
            "formulasi": {
                "p_str": str(p_expr),
                "C_str": str(C_expr),
                "R_str": str(R_expr),
                "pi_str": str(pi_expr),
                "p_latex": sp.latex(p_expr),
                "C_latex": sp.latex(C_expr),
                "R_latex": sp.latex(R_expr),
                "pi_latex": sp.latex(pi_expr),
            },
            "ordo": {
                "derajat": ordo_pi,
                "valid": True,
                "pesan": pesan_ordo,
            },
            "turunan_pertama": {
                "expr_str": str(pi_prime),
                "latex": sp.latex(pi_prime),
                "persamaan": f"{pi_prime} = 0",
                "titik_kritis": [str(tk) for tk in titik_kritis_real],
            },
            "turunan_kedua": {
                "expr_str": str(pi_double_prime),
                "latex": sp.latex(pi_double_prime),
                "evaluasi_titik": evaluasi_titik,
            },
            "hasil_optimal": titik_maksimum,
            "grafik_base64": grafik_base64,
            "data_grafik": data_grafik,
        }

    except Exception as e:
        return {
            "status": "error",
            "pesan": f"Terjadi kesalahan komputasi: {str(e)}",
        }


def cetak_hasil_cli(hasil: dict):
    """Menampilkan hasil optimasi ke terminal secara estetik dan rapi."""
    garis = "=" * 75
    print("\n" + garis)
    print("      HASIL ANALISIS OPTIMASI BIAYA & KEUNTUNGAN (KALKULUS DASAR)")
    print(garis)

    if hasil.get("status") == "error":
        print(f"\n[ERROR]: {hasil.get('pesan')}")
        return

    f = hasil["formulasi"]
    print("\n--- [TAHAP 1: FORMULASI FUNGSI PRODUKSI] ---")
    print(f"Harga Jual per Unit  : p(x)  = {f['p_str']}")
    print(f"Total Biaya          : C(x)  = {f['C_str']}")
    print(f"Total Pendapatan     : R(x)  = p(x) . x = {f['R_str']}")
    print(f"Total Keuntungan     : pi(x) = R(x) - C(x) = {f['pi_str']}")

    print("\n--- [TAHAP 2: VALIDASI ORDO FUNGSI] ---")
    print(f"Ordo Fungsi pi(x)    : {hasil['ordo']['derajat']} (Ordo >= 2: Memenuhi syarat)")

    print("\n--- [TAHAP 3: SYARAT KEUNTUNGAN MAKSIMUM (TURUNAN PERTAMA = 0)] ---")
    tp = hasil["turunan_pertama"]
    print(f"Turunan Pertama      : pi'(x) = {tp['expr_str']}")
    print(f"Persamaan Stasioner  : {tp['persamaan']}")
    print(f"Titik-titik Kritis   : {tp['titik_kritis']}")

    print("\n--- [TAHAP 4: UJI TURUNAN KEDUA (d^2(pi)/dx^2)] ---")
    tked = hasil["turunan_kedua"]
    print(f"Turunan Kedua        : pi''(x) = {tked['expr_str']}")
    for ev in tked["evaluasi_titik"]:
        print(f"\n  * Titik x = {ev['titik_kritis_str']} (~ {ev['x_val']:.2f} unit)")
        print(f"    pi''({ev['titik_kritis_str']}) = {ev['turunan_kedua_val']:.4f}")
        print(f"    Status Uji : >>> {ev['kategori']} <<< ({ev['penjelasan']})")
        print(f"    Laba pi(x) : Rp {format_rupiah(ev['pi_val'])}")

    print("\n" + "-" * 75)
    print("--- [TAHAP 5: KESIMPULAN HASIL OPTIMUM] ---")
    print("-" * 75)
    opt = hasil["hasil_optimal"]
    if opt:
        print(f"Produksi Optimal (x*)      : {opt['x_exact']} unit (~ {format_rupiah(opt['x'])} unit)")
        print(f"Harga Jual Optimal p(x*)   : Rp {format_rupiah(opt['harga_per_unit'])}")
        print(f"Total Pendapatan R(x*)     : Rp {format_rupiah(opt['total_pendapatan'])}")
        print(f"Total Biaya C(x*)          : Rp {format_rupiah(opt['total_biaya'])}")
        print(f"Total Keuntungan Maks pi*  : Rp {format_rupiah(opt['keuntungan_maksimal'])}")
        print(f"Nilai Turunan Kedua        : {opt['turunan_kedua']:.4f} (< 0, Terbukti Maksimal!)")
    else:
        print("Tidak ada titik kritis bernilai positif (x > 0) yang berstatus Keuntungan Maksimal.")


def main():
    """Menu CLI interaktif jika dijalankan dari terminal."""
    while True:
        print("\n" + "=" * 75)
        print("   ENGINE OPTIMASI KALKULUS BIAYA & KEUNTUNGAN (DINAMIS & WEB-READY)")
        print("=" * 75)
        print("Pilih Mode Penggunaan:")
        print("  [1] Gunakan Fungsi Bawaan dari file fungsi.py")
        print("  [2] Input Rumus Dinamis p(x) dan C(x)")
        print("  [3] Jalankan Contoh Kasus Studi Kalkulus (Ordo 2 & Ordo 3)")
        print("  [4] Keluar")
        print("-" * 75)

        pilihan = input("Pilih menu [1/2/3/4]: ").strip()

        if pilihan == '1':
            hasil = hitung_optimasi()
            cetak_hasil_cli(hasil)
        elif pilihan == '2':
            p_in = input("Masukkan rumus harga per unit p(x) : ").strip()
            C_in = input("Masukkan rumus total biaya C(x)    : ").strip()
            hasil = hitung_optimasi(p_in, C_in)
            cetak_hasil_cli(hasil)
        elif pilihan == '3':
            print("\nPilih Kasus Studi:")
            for k, v in CONTOH_KASUS.items():
                print(f"  [{k}] {v['nama']} -> p(x)={v['p_str']}, C(x)={v['C_str']}")
            sub = input("Nomor kasus [1/2/3]: ").strip()
            try:
                sub_int = int(sub)
                if sub_int in CONTOH_KASUS:
                    p_in = CONTOH_KASUS[sub_int]["p_str"]
                    C_in = CONTOH_KASUS[sub_int]["C_str"]
                    hasil = hitung_optimasi(p_in, C_in)
                    cetak_hasil_cli(hasil)
            except ValueError:
                print("Batal.")
        elif pilihan == '4':
            print("\nTerima kasih!")
            break


if __name__ == "__main__":
    main()
