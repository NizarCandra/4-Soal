# ==========================================
# KALKULATOR KONVERSI SUHU
# ==========================================

# ===============================
# FUNGSI KONVERSI DASAR
# ===============================

def c_to_f(c): return (c * 9/5) + 32
def c_to_k(c): return c + 273.15
def c_to_r(c): return c * 4/5

def f_to_c(f): return (f - 32) * 5/9
def k_to_c(k): return k - 273.15
def r_to_c(r): return r * 5/4

# ===============================
# KLASIFIKASI SUHU (BERDASARKAN CELSIUS)
# ===============================

def klasifikasi_suhu(c):
    if c <= 0:
        return "Beku"
    elif 1 <= c <= 15:
        return "Dingin"
    elif 16 <= c <= 25:
        return "Normal"
    elif 26 <= c <= 35:
        return "Panas"
    else:
        return "Sangat Panas"

# ===============================
# KONVERSI UMUM (SEMUA KOMBINASI)
# ===============================

def konversi_suhu(dari, ke, nilai):

    # Ubah dulu ke Celsius
    if dari == "C":
        c = nilai
    elif dari == "F":
        c = f_to_c(nilai)
    elif dari == "K":
        c = k_to_c(nilai)
    elif dari == "R":
        c = r_to_c(nilai)
    else:
        raise ValueError("Skala tidak valid")

    # Dari Celsius ke tujuan
    if ke == "C":
        return c
    elif ke == "F":
        return c_to_f(c)
    elif ke == "K":
        return c_to_k(c)
    elif ke == "R":
        return c_to_r(c)
    else:
        raise ValueError("Skala tidak valid")

# ===============================
# MENU KONVERSI SATUAN
# ===============================

def menu_konversi():
    try:
        print("\nGunakan kode skala:")
        print("C = Celsius")
        print("F = Fahrenheit")
        print("K = Kelvin")
        print("R = Reaumur")

        dari = input("Dari: ").upper()
        ke = input("Ke: ").upper()
        nilai = float(input("Nilai: "))

        hasil = konversi_suhu(dari, ke, nilai)

        # Dapatkan nilai dalam Celsius untuk klasifikasi
        if dari == "C":
            c = nilai
        else:
            c = konversi_suhu(dari, "C", nilai)

        print(f"Hasil: {hasil:.2f}°{ke}")
        print("Klasifikasi:", klasifikasi_suhu(c))

    except Exception as e:
        print("Error:", e)

# ===============================
# TABEL KONVERSI 0°C - 100°C
# ===============================

def tabel_konversi():
    try:
        print("\n=== TABEL KONVERSI 0°C - 100°C (STEP 10) ===")
        print("C\tF\tK\tR")
        print("-"*40)

        for c in range(0, 101, 10):
            f = c_to_f(c)
            k = c_to_k(c)
            r = c_to_r(c)
            print(f"{c}\t{f:.1f}\t{k:.1f}\t{r:.1f}")

    except Exception as e:
        print("Error:", e)

# ===============================
# MENU UTAMA KALKULATOR SUHU
# ===============================

def kalkulator_suhu():
    while True:
        print("\n=== KALKULATOR SUHU ===")
        print("1. Konversi Satuan")
        print("2. Tabel Konversi")
        print("3. Klasifikasi Suhu")
        print("0. Keluar")

        pilih = input("Pilih: ")

        if pilih == "1":
            menu_konversi()

        elif pilih == "2":
            tabel_konversi()

        elif pilih == "3":
            try:
                c = float(input("Masukkan suhu dalam Celsius: "))
                print("Klasifikasi:", klasifikasi_suhu(c))
            except:
                print("Input tidak valid")

        elif pilih == "0":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid")

# ===============================
# JALANKAN PROGRAM
# ===============================
kalkulator_suhu()