# ==========================================
# SISTEM KALKULATOR MULTI-FUNGSI
# ==========================================

history = []

# ==========================================
# UTILITAS HISTORY
# ==========================================

def tambah_history(teks):
    global history
    history.append(teks)
    if len(history) > 10:
        history.pop(0)

def tampil_history():
    if not history:
        print("Belum ada riwayat.")
    else:
        print("\n=== 10 RIWAYAT TERAKHIR ===")
        for i, h in enumerate(history, 1):
            print(f"{i}. {h}")

def export_history():
    try:
        with open("hasil_kalkulator.txt", "w") as file:
            for h in history:
                file.write(h + "\n")
        print("Berhasil export ke hasil_kalkulator.txt")
    except:
        print("Gagal export file.")


# ==========================================
# 1️⃣ KALKULATOR ARITMATIKA
# ==========================================

def kalkulator_aritmatika():
    try:
        a = float(input("Angka pertama: "))
        op = input("Operator (+ - * /): ")
        b = float(input("Angka kedua: "))

        if op == "+":
            hasil = a + b
        elif op == "-":
            hasil = a - b
        elif op == "*":
            hasil = a * b
        elif op == "/":
            if b == 0:
                print("Tidak bisa dibagi nol!")
                return
            hasil = a / b
        else:
            print("Operator tidak valid!")
            return

        print("Hasil:", hasil)
        tambah_history(f"Aritmatika: {a} {op} {b} = {hasil}")

    except:
        print("Input tidak valid!")


# ==========================================
# 2️⃣ KALKULATOR SUHU
# ==========================================

def kalkulator_suhu():
    try:
        nilai = float(input("Masukkan suhu: "))
        dari = input("Dari (C/F/K): ").upper()
        ke = input("Ke (C/F/K): ").upper()

        if dari == ke:
            hasil = nilai
        elif dari == "C" and ke == "F":
            hasil = (nilai * 9/5) + 32
        elif dari == "C" and ke == "K":
            hasil = nilai + 273
        elif dari == "F" and ke == "C":
            hasil = (nilai - 32) * 5/9
        elif dari == "K" and ke == "C":
            hasil = nilai - 273
        else:
            print("Konversi tidak valid!")
            return

        print("Hasil:", hasil)
        tambah_history(f"Suhu: {nilai}{dari} → {hasil}{ke}")

    except:
        print("Input tidak valid!")


# ==========================================
# 3️⃣ KONVERSI BILANGAN
# ==========================================

def digit_to_char(d):
    if d < 10:
        return str(d)
    return chr(d - 10 + ord('A'))

def char_to_digit(c):
    if c.isdigit():
        return int(c)
    return ord(c.upper()) - ord('A') + 10

def desimal_ke_basis(n, base):
    if n == 0:
        return "0"
    hasil = ""
    while n > 0:
        hasil = digit_to_char(n % base) + hasil
        n //= base
    return hasil

def basis_ke_desimal(angka, base):
    hasil = 0
    panjang = len(angka)
    for i in range(panjang):
        digit = char_to_digit(angka[i])
        hasil += digit * (base ** (panjang - i - 1))
    return hasil

def kalkulator_konversi():
    try:
        base_map = {
            "BINER": 2,
            "OKTAL": 8,
            "DESIMAL": 10,
            "HEKSADESIMAL": 16
        }

        dari = input("Dari (BINER/OKTAL/DESIMAL/HEKSADESIMAL): ").upper()
        ke = input("Ke (BINER/OKTAL/DESIMAL/HEKSADESIMAL): ").upper()
        angka = input("Nilai: ")

        if dari not in base_map or ke not in base_map:
            print("Basis tidak valid!")
            return

        base_from = base_map[dari]
        base_to = base_map[ke]

        if base_from != 10:
            desimal = basis_ke_desimal(angka, base_from)
        else:
            desimal = int(angka)

        if base_to != 10:
            hasil = desimal_ke_basis(desimal, base_to)
        else:
            hasil = str(desimal)

        print("Hasil:", hasil)
        tambah_history(f"Konversi: {angka} {dari} → {hasil} {ke}")

    except:
        print("Input tidak valid!")


# ==========================================
# MENU UTAMA
# ==========================================

def main():
    while True:
        print("""
╔══════════════════════════════════════╗
║     SISTEM KALKULATOR MULTI-FUNGSI  ║
╠══════════════════════════════════════╣
║  1. Kalkulator Aritmatika           ║
║  2. Kalkulator Suhu                 ║
║  3. Kalkulator Konversi Bilangan    ║
║  4. Riwayat Perhitungan             ║
║  5. Export Hasil ke File            ║
║  0. Keluar                          ║
╚══════════════════════════════════════╝
""")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            kalkulator_aritmatika()
        elif pilih == "2":
            kalkulator_suhu()
        elif pilih == "3":
            kalkulator_konversi()
        elif pilih == "4":
            tampil_history()
        elif pilih == "5":
            export_history()
        elif pilih == "0":
            print("Program selesai.")
            break
        else:
            print("Menu tidak valid!")


# ==========================================
# JALANKAN PROGRAM
# ==========================================

main()