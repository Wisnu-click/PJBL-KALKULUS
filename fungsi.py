"""
=============================================================================
MODUL FUNGSI BIAYA DAN HARGA DINAMIS (fungsi.py)
Projek Akhir Kalkulus Dasar: Optimasi Biaya dan Keuntungan Produksi
=============================================================================
File ini dirancang modular dan DINAMIS untuk kebutuhan:
1. Skrip kalkulus Python standalone
2. Backend aplikasi Web (Flask / FastAPI / Django / REST API)
3. Komputasi simbolik dan numerik interaktif

Fitur Utama:
- Class `ModelFungsiDinamis`: Menyimpan dan mengevaluasi fungsi p(x) dan C(x) secara dinamis.
- Parsing ekspresi matematika dari string (misal: input form HTML / payload JSON).
- Validasi ordo polinomial (derajat >= 2).
- Export fungsi p(x) dan C(x) yang tetap kompatibel dengan 'from fungsi import p, C'.
=============================================================================
"""

import re
import sympy as sp

# ---------------------------------------------------------------------------
# 1. SIMBOL VARIABEL
# ---------------------------------------------------------------------------
# x merepresentasikan jumlah unit yang diproduksi (bilangan riil non-negatif)
x = sp.Symbol('x', real=True)


# ---------------------------------------------------------------------------
# 2. SANITASI & PARSER EKSPRESI MATEMATIKA DINAMIS
# ---------------------------------------------------------------------------
def bersihkan_rumus(teks: str) -> str:
    """
    Menstandarkan rumus matematika dari input pengguna web atau terminal:
    - Menghilangkan spasi berlebih
    - Mengubah operator pangkat '^' menjadi '**'
    - Menangani perkalian implisit (misal '2x' menjadi '2*x', '3.5x' menjadi '3.5*x')
    - Menangani kurung implisit (misal '2(x)' menjadi '2*(x)')
    """
    if not isinstance(teks, str):
        teks = str(teks)
    
    s = teks.strip()
    s = s.replace('^', '**')
    # Perkalian implisit angka dengan huruf (misal: 2x -> 2*x, 0.5x -> 0.5*x)
    s = re.sub(r'(\d+(?:\.\d+)?)\s*([a-zA-Z])', r'\1*\2', s)
    # Perkalian implisit kurung tutup dengan kurung buka: (a)(b) -> (a)*(b)
    s = re.sub(r'\)\s*\(', r')*(', s)
    # Perkalian implisit angka dengan kurung: 2(x + 1) -> 2*(x + 1)
    s = re.sub(r'(\d+(?:\.\d+)?)\s*\(', r'\1*(', s)
    return s


def parse_ke_simbolik(teks_rumus, simbol=x):
    """
    Mengonversi teks rumus matematika (string) menjadi objek SymPy Expression.
    Aman untuk dipanggil dari controller/route web.
    """
    rumus_bersih = bersihkan_rumus(teks_rumus)
    expr = sp.sympify(rumus_bersih, locals={'x': simbol})
    return expr


def cek_derajat_polinomial(expr, simbol=x) -> int:
    """
    Menghitung derajat (ordo) tertinggi polinomial.
    """
    expr_expanded = sp.expand(expr)
    poly = sp.Poly(expr_expanded, simbol)
    return poly.degree()


def validasi_ordo_keuntungan(pi_expr, simbol=x):
    """
    Memvalidasi syarat ordo:
    Pastikan ordo fungsi keuntungan adalah dua (persamaan kuadrat) atau diatasnya.
    Mengembalikan: (is_valid: bool, derajat: int, pesan: str)
    """
    try:
        deg = cek_derajat_polinomial(pi_expr, simbol)
        if deg >= 2:
            return True, deg, f"Memenuhi syarat: Ordo fungsi keuntungan pi(x) adalah {deg} (ordo >= 2)."
        else:
            return False, deg, (
                f"Tidak memenuhi syarat: Ordo fungsi keuntungan pi(x) adalah {deg}. "
                "Syarat kalkulus optimasi: ordo fungsi harus kuadrat (ordo 2) atau diatasnya "
                "agar turunan kedua tidak bernilai 0 dan titik optimum dapat divalidasi!"
            )
    except Exception as e:
        return False, 0, f"Gagal menganalisis ordo fungsi: {str(e)}"


# ---------------------------------------------------------------------------
# 3. CLASS MODEL FUNGSI DINAMIS (UNTUK WEBSITE & BACKEND)
# ---------------------------------------------------------------------------
class ModelFungsiDinamis:
    """
    Kelas model yang menampung fungsi p(x) dan C(x) secara dinamis.
    Dapat diinstansiasi berulang kali untuk setiap request sesi web yang berbeda.
    """
    def __init__(self, p_input="1000 - 2*x", C_input="x**2 + 100*x + 5000"):
        self.p_expr = None
        self.C_expr = None
        self.set_fungsi(p_input, C_input)

    def set_fungsi(self, p_input, C_input):
        """
        Mengubah fungsi p(x) dan C(x) secara dinamis saat runtime.
        Menerima input berupa string ekspresi, ekspresi Sympy, atau callable.
        """
        if isinstance(p_input, str):
            self.p_expr = parse_ke_simbolik(p_input, x)
        elif isinstance(p_input, sp.Basic):
            self.p_expr = p_input
        elif callable(p_input):
            self.p_expr = p_input(x)
        else:
            self.p_expr = sp.sympify(p_input)

        if isinstance(C_input, str):
            self.C_expr = parse_ke_simbolik(C_input, x)
        elif isinstance(C_input, sp.Basic):
            self.C_expr = C_input
        elif callable(C_input):
            self.C_expr = C_input(x)
        else:
            self.C_expr = sp.sympify(C_input)

        return self

    def p(self, val):
        """
        Mengevaluasi harga jual per unit p(x).
        Bisa dipanggil dengan simbol x (untuk kalkulus) atau angka float/int (untuk evaluasi).
        """
        if isinstance(val, (sp.Basic, sp.Symbol)):
            return self.p_expr.subs(x, val)
        return float(self.p_expr.subs(x, val).evalf())

    def C(self, val):
        """
        Mengevaluasi total biaya produksi C(x).
        Bisa dipanggil dengan simbol x (untuk kalkulus) atau angka float/int (untuk evaluasi).
        """
        if isinstance(val, (sp.Basic, sp.Symbol)):
            return self.C_expr.subs(x, val)
        return float(self.C_expr.subs(x, val).evalf())

    def get_pendapatan_expr(self):
        """Menghasilkan ekspresi R(x) = p(x) * x"""
        return sp.expand(self.p_expr * x)

    def get_keuntungan_expr(self):
        """Menghasilkan ekspresi pi(x) = R(x) - C(x)"""
        return sp.expand(self.get_pendapatan_expr() - self.C_expr)


# ---------------------------------------------------------------------------
# 4. INSTANCE GLOBAL & FUNGSI DEFAULT
# ---------------------------------------------------------------------------
# Instance global default untuk mendukung impor langsung: 'from fungsi import p, C'
_model_default = ModelFungsiDinamis("1000 - 2*x", "x**2 + 100*x + 5000")


def p(val):
    """
    Fungsi harga per unit p(x).
    Dinamis: Selalu merujuk pada model aktif.
    """
    return _model_default.p(val)


def C(val):
    """
    Fungsi total biaya C(x).
    Dinamis: Selalu merujuk pada model aktif.
    """
    return _model_default.C(val)


def atur_fungsi_global(p_baru, C_baru):
    """
    Mengubah rumus p(x) dan C(x) pada modul fungsi secara global.
    Memungkinkan file lain yang mengimpor 'p' dan 'C' langsung mendapatkan rumus baru.
    """
    return _model_default.set_fungsi(p_baru, C_baru)


def get_model_global():
    """Mengambil instance model aktif saat ini."""
    return _model_default


# ---------------------------------------------------------------------------
# 5. PRESET CONTOH KASUS STUDI KALKULUS
# ---------------------------------------------------------------------------
CONTOH_KASUS = {
    1: {
        "id": "standar_kuadrat",
        "nama": "Kasus Standar (Ordo 2 - Persamaan Kuadrat)",
        "deskripsi": "Fungsi laba berbentuk parabola terbalik dengan 1 titik puncak keuntungan maksimum.",
        "p_str": "1000 - 2*x",
        "C_str": "x**2 + 100*x + 5000",
    },
    2: {
        "id": "biaya_kubik",
        "nama": "Kasus Biaya Kubik (Ordo 3 - Menampilkan Titik Min & Maks)",
        "deskripsi": "Fungsi laba kubik yang memiliki 2 titik kritis (d^2pi/dx^2 > 0 untuk titik minimum, dan d^2pi/dx^2 < 0 untuk titik maksimum).",
        "p_str": "1500 - 2*x",
        "C_str": "x**3 - 62*x**2 + 2400*x + 2000",
    },
    3: {
        "id": "permintaan_kuadrat",
        "nama": "Kasus Permintaan Kuadrat (Ordo 3)",
        "deskripsi": "Kurva permintaan elastis non-linear berderajat dua dengan biaya variabel tetap.",
        "p_str": "1200 - 0.5*x**2",
        "C_str": "300*x + 1000",
    }
}
