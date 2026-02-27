import math
import re

# ===============================
# FUNGSI OPERASI DASAR
# ===============================
def tambah(a, b): return a + b
def kurang(a, b): return a - b
def kali(a, b): return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol!")
    return a / b

def pangkat(a, b): return a ** b
def modulo(a, b): return a % b

def akar(x):
    if x < 0:
        raise ValueError("Akar negatif tidak valid!")
    return math.sqrt(x)

# ===============================
# EKSEKUSI OPERATOR
# ===============================
def hitung(a, b, op):
    if op == '+': return tambah(a, b)
    if op == '-': return kurang(a, b)
    if op == '*': return kali(a, b)
    if op == '/': return bagi(a, b)
    if op == '^': return pangkat(a, b)
    if op == '%': return modulo(a, b)

# ===============================
# MODE ILMIAH
# ===============================
def mode_ilmiah():
    print("\n=== MODE ILMIAH ===")
    print("1. sin")
    print("2. cos")
    print("3. tan")
    print("4. log10")
    print("5. ln")

    try:
        pilih = input("Pilih operasi: ")
        angka = float(input("Masukkan angka: "))

        if pilih == "1":
            hasil = math.sin(math.radians(angka))
        elif pilih == "2":
            hasil = math.cos(math.radians(angka))
        elif pilih == "3":
            hasil = math.tan(math.radians(angka))
        elif pilih == "4":
            hasil = math.log10(angka)
        elif pilih == "5":
            hasil = math.log(angka)
        else:
            print("Pilihan tidak valid")
            return

        print("Hasil:", hasil)

    except Exception as e:
        print("Terjadi kesalahan:", e)

# ===============================
# EVALUASI EKSPRESI (FORMAT SESUAI SOAL)
# ===============================
def evaluasi_ekspresi(expr):

    tokens = re.findall(r'\d+\.?\d*|[+\-*/%^]', expr)

    # STEP 1: kerjakan *, /, %, ^
    i = 0
    while i < len(tokens):
        if tokens[i] in ['*', '/', '%', '^']:
            a = float(tokens[i-1])
            op = tokens[i]
            b = float(tokens[i+1])

            hasil = hitung(a, b, op)

            tokens[i-1:i+2] = [str(hasil)]
            i = 0
        else:
            i += 1

    langkah_str = " ".join(tokens)

    # STEP 2: kerjakan + dan -
    hasil = float(tokens[0])
    i = 1
    while i < len(tokens):
        op = tokens[i]
        angka = float(tokens[i+1])
        hasil = hitung(hasil, angka, op)
        i += 2

    return hasil, langkah_str

# ===============================
# OPERASI DASAR
# ===============================
def operasi_dasar():
    print("\n=== OPERASI DASAR ===")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Pangkat (^)")
    print("6. Modulo (%)")
    print("7. Akar Kuadrat (√)")

    try:
        pilih = input("Pilih operasi: ")

        if pilih == "7":
            x = float(input("Masukkan angka: "))
            print("Hasil:", akar(x))
            return

        a = float(input("Angka pertama: "))
        b = float(input("Angka kedua: "))

        if pilih == "1": hasil = tambah(a, b)
        elif pilih == "2": hasil = kurang(a, b)
        elif pilih == "3": hasil = kali(a, b)
        elif pilih == "4": hasil = bagi(a, b)
        elif pilih == "5": hasil = pangkat(a, b)
        elif pilih == "6": hasil = modulo(a, b)
        else:
            print("Pilihan tidak valid")
            return

        print("Hasil:", hasil)

    except Exception as e:
        print("Terjadi kesalahan:", e)

# ===============================
# MENU UTAMA
# ===============================
def kalkulator_aritmatika():
    while True:
        print("\n=== KALKULATOR ARITMATIKA ===")
        print("1. Operasi Dasar")
        print("2. Operasi Ilmiah")
        print("3. Ekspresi Berantai")
        print("0. Keluar")

        pilih = input("Pilih: ")

        if pilih == "1":
            operasi_dasar()

        elif pilih == "2":
            mode_ilmiah()

        elif pilih == "3":
            expr = input("Masukkan ekspresi: ")
            try:
                hasil, langkah = evaluasi_ekspresi(expr)
                print("Hasil:", hasil)
                print(f"Langkah: {langkah} = {hasil}")
            except Exception as e:
                print("Error:", e)

        elif pilih == "0":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid")

# ===============================
# JALANKAN PROGRAM
# ===============================
kalkulator_aritmatika()