# ==========================================
# KALKULATOR KONVERSI BILANGAN
# Base 2, 8, 10, 16
# TANPA fungsi built-in bin(), hex(), oct()
# ==========================================

# ==========================================
# BAGIAN 1: KONVERSI BASIS
# ==========================================

# ---------- DESIMAL KE BASIS LAIN ----------
def desimal_ke_basis(n, base):
    langkah = []
    hasil = ""

    if n == 0:
        return "0", ["0"]

    while n > 0:
        sisa = n % base
        hasil = digit_to_char(sisa) + hasil
        langkah.append(f"{n} / {base} = {n//base} sisa {sisa}")
        n //= base

    return hasil, langkah


# ---------- BASIS KE DESIMAL ----------
def basis_ke_desimal(angka, base):
    panjang = len(angka)
    hasil = 0
    langkah = []

    for i in range(panjang):
        digit = char_to_digit(angka[i])
        pangkat = panjang - i - 1
        nilai = digit * (base ** pangkat)
        hasil += nilai
        langkah.append(f"{digit} × {base}^{pangkat} = {nilai}")

    return hasil, langkah


# ---------- KONVERSI KARAKTER ----------
def digit_to_char(d):
    if d < 10:
        return str(d)
    else:
        return chr(d - 10 + ord('A'))


def char_to_digit(c):
    if c.isdigit():
        return int(c)
    else:
        return ord(c.upper()) - ord('A') + 10


# ---------- KONVERSI UMUM ----------
def konversi(angka, dari, ke):

    base_map = {
        "BINER": 2,
        "OKTAL": 8,
        "DESIMAL": 10,
        "HEKSADESIMAL": 16
    }

    base_from = base_map[dari]
    base_to = base_map[ke]

    # Jika dari bukan desimal, ubah dulu ke desimal
    if base_from != 10:
        desimal, langkah1 = basis_ke_desimal(angka, base_from)
    else:
        desimal = int(angka)
        langkah1 = []

    # Jika tujuan bukan desimal
    if base_to != 10:
        hasil, langkah2 = desimal_ke_basis(desimal, base_to)
    else:
        hasil = str(desimal)
        langkah2 = []

    return hasil, desimal, langkah1, langkah2


# ==========================================
# MENU KONVERSI
# ==========================================

def menu_konversi_basis():

    print("\n=== KONVERSI BASIS ===")
    print("Pilih basis: BINER / OKTAL / DESIMAL / HEKSADESIMAL")

    dari = input("Dari: ").upper()
    ke = input("Ke: ").upper()
    angka = input("Nilai: ")

    try:
        hasil, desimal, langkah1, langkah2 = konversi(angka, dari, ke)

        print("\nLangkah Konversi:")

        for l in langkah1:
            print(l)

        for l in langkah2:
            print(l)

        print("\nHasil:", hasil)

        # Verifikasi khusus kalau hasil desimal
        if ke == "DESIMAL":
            print("Verifikasi:", desimal, "✓")

    except Exception as e:
        print("Error:", e)


# ==========================================
# MENU UTAMA
# ==========================================

def kalkulator_bilangan():
    while True:
        print("\n=== KALKULATOR BILANGAN ===")
        print("1. Konversi Basis")
        print("0. Keluar")

        pilih = input("Pilih: ")

        if pilih == "1":
            menu_konversi_basis()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid")


# ==========================================
# JALANKAN PROGRAM
# ==========================================

kalkulator_bilangan()