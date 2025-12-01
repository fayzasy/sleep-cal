import random

# ==========================================================
# DATABASE MAKANAN (abaikan gramasi)
# ==========================================================
def buat_database_makanan():
    nama = [
        # Makanan Pokok
        "nasi putih",
        "nasi merah",
        "kentang rebus",
        "ubi jalar",
        "singkong",
        "roti putih",
        "roti gandum",
        "mi goreng instan",

        # Lauk dan Sayur
        "dada ayam goreng (dengan kulit)",
        "dada ayam goreng (tanpa kulit)",
        "bebek goreng",
        "ikan kembung",
        "ikan lele goreng",
        "ikan salmon panggang",
        "udang goreng tepung",
        "bakso sapi",
        "chicken nugget",
        "telur orak arik",
        "telur rebus",
        "telur dadar",
        "telur ceplok",
        "tempe goreng",
        "tempe bacem",
        "tahu bacem",
        "tahu isi",
        "tahu bakso",
        "tahu sumedang",
        "tumis labu siam",
        "tumis kangkung",
        "tumis kacang panjang dan tempe",
        "sambal goreng kentang",
        "perkedel kentang"
    ]

    kalori = [
        # Makanan Pokok
        175, 110, 87, 86, 160, 66, 67, 350,

        # Lauk dan Sayur
        216, 184, 286, 167, 105, 171, 150, 202, 297, 199, 68, 93, 92,
        118, 157, 119, 124, 119, 113, 106, 155, 102, 107, 117
    ]

    return nama, kalori


# ==========================================================
# DATABASE PESAN (KALORI) -> RANDOM WARNING
# ==========================================================
def buat_database_pesan_kalori():
    pesan_kurang = [
        "Kebutuhan kalori kamu kurang! Efeknya kamu bakal gampang lemas. Inget masih ada kuis, praktikum, proyek, dan ujian yang harus dihadapi.",
        "Gimana mau belajar kalau pusing dan susah konsentrasi gara-gara kurang kalori. Gimana mau masuk jurusan impian coba?!",
        "Mungkin hari ini belum terasa, tapi kekuatan fisik kamu akan menurun setiap kali asupan kalori kamu kurang dari kebutuhan harian.",
        "Makan yang teratur dong! Kalau anak rantau kaya kamu sakit siapa yang rawat? Faktanya kekurangan asupan kalori membuat imunitas menurun.",
        "Kalau mood kamu lagi jelek, bukan salah siapa pun. Mungkin kamu lagi kekurangan asupan kalori. Jangan lupa makan ya sayang"
    ]

    pesan_pas = "Kebutuhan kalori kamu sudah terpenuhi nih, pertahankan ya!"

    pesan_lebih = [
        "Wahh asupan kalori kamu berlebihan nih! Besok olahraga ya! Ntar kalau obesitas crush fineshyt lu ilfeel.",
        "Kalori kamu over nih 😭 Besok coba jalan kaki/naik turun tangga biar kebakar dikit ya!",
        "Asupan kalori hari ini kebanyakan. Besok kurangi gorengan dan minuman manis, gas pola makan lebih rapi!",
        "Over kalori detected! Kalau besok masih pengen jajan, imbangi dengan porsi nasi lebih dikit yaa.",
        "Kalori kamu berlebih. Coba besok pilih lauk yang dipanggang/rebus biar lebih seimbang!"
    ]

    return pesan_kurang, pesan_lebih, pesan_pas


# ==========================================================
# CARI KALORI DALAM DATABASE
# ==========================================================
def cari_kalori(makanan, daftar_nama, daftar_kalori):
    makanan = makanan.strip().lower()

    i = 0
    panjang = len(daftar_nama)
    while i < panjang:
        if makanan == daftar_nama[i]:
            return daftar_kalori[i]
        i = i + 1
    return -1


# ==========================================================
# HITUNG KALORI IDEAL HARIAN (no lib, no math)
# rumus: 22 * (tinggi(meter)^2) * 30
# ==========================================================
def hitung_kalori_ideal(berat, tinggi):
    tinggi_m = tinggi / 100
    kuadrat = tinggi_m * tinggi_m
    kebutuhan = 22 * kuadrat * 30
    return kebutuhan


# ==========================================================
# INPUT MAKANAN: 1 HARI 3X (sarapan/siang/malam)
# user bebas input banyak item dipisah koma
# return: total_kalori_hari (int)
# ==========================================================
def input_data_makanan(daftar_nama, daftar_kalori):
    daftar_waktu = ["sarapan", "siang", "malam"]
    total_kalori_hari = 0

    w = 0
    while w < 3:
        waktu = daftar_waktu[w]
        teks = input("  Masukkan makanan " + waktu + " (pisah dengan koma): ")
        daftar_makanan = teks.split(",")

        j = 0
        while j < len(daftar_makanan):
            nama_makanan = daftar_makanan[j].strip().lower()

            if nama_makanan != "":
                kal = cari_kalori(nama_makanan, daftar_nama, daftar_kalori)

                if kal == -1:
                    print("  '" + nama_makanan + "' tidak ada di database.")
                    kal = int(input("  Masukkan kalori untuk '" + nama_makanan + "': "))

                total_kalori_hari = total_kalori_hari + kal

            j = j + 1

        w = w + 1

    return total_kalori_hari


# ==========================================================
# ANALISIS: 1 HARI (langsung total harian)
# ==========================================================
def analisis_kalori(total_hari_ini, kebutuhan_ideal):
    pesan_kurang, pesan_lebih, pesan_pas = buat_database_pesan_kalori()
    kebutuhan_bulat = int(kebutuhan_ideal)

    selisih = total_hari_ini - kebutuhan_bulat
    if selisih < 0:
        selisih_abs = -selisih
    else:
        selisih_abs = selisih

    print("\n=== HASIL KALORI HARI INI ===")
    print("Total kalori hari ini        :", total_hari_ini, "kkal")
    print("Kebutuhan kalori ideal harian:", kebutuhan_bulat, "kkal")

    toleransi = 50  # biar "terpenuhi" gak harus pas banget

    if selisih > toleransi:
        print("Kesimpulan: Kelebihan", selisih_abs, "kkal")
        print(random.choice(pesan_lebih))
    elif selisih < -toleransi:
        print("Kesimpulan: Kekurangan", selisih_abs, "kkal")
        print(random.choice(pesan_kurang))
    else:
        print("Kesimpulan: Terpenuhi (selisih", selisih, "kkal)")
        print(pesan_pas)
