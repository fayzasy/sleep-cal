import random

# ==========================================================
# DATABASE PESAN (TIDUR)
# ==========================================================
def buat_database_pesan_tidur():
    pesan_kurang = [
        "Apakah Anda tahu? Kurang tidur menyebabkan fungsi otak menurun! Jagalah jadwal tidur Anda!",
        "Pengen diet tapi begadang mulu? Pantes gagal diet terus! Kurang tidur bisa bikin berat badan naik drastis, lho! Tipsnya, jangan konsumsi makanan berat sebelum tidur!",
        "Selalu mental breakdown 24/7? Mungkin karena Anda kurang tidur! Seimbangkan jadwal tidur dan akademik Anda!",
        "Jalanan Jatinangor sudah cukup berbahaya! Jangan asal-asalan berkendara karena kurang tidur! Tips dari kami: Jaga rutinitas tidurmu biar tetap fokus!",
        "Mudah lupa? Kurang tidur membuat fungsi otak tidak optimal, biasakan olahraga rutin agar tidur lebih nyenyak!"
    ]

    pesan_lebih = [
        "Mahasiswa ITB memang kurang tidur, tapi kelebihan tidur juga gak baik! Coba mulai buat jadwal tidur agar jam tidur ideal!",
        "Sakit punggung setelah bangun? Tidur berlebihan bisa menyebabkan otot kurang aktif, cobalah rutin olahraga untuk menstabilkan pola tidurmu!",
        "Berat badan makin naik, padahal udah kurang-kurangin makan. Tidur berlebihan bisa menyebabkan obesitas! Makannya hindari konsumsi kafein agar pola tidur lebih teratur!",
        "Mood gak teratur dan rasanya mager terus? Itu bisa terjadi karena tidur terlalu lama berhubungan dengan kesehatan mental. Atur kembali durasi tidur agar tetap seimbang dan sehat!",
        "Pulang-pulang kuliah langsung tidur itu boleh, tapi jangan sampai kalian kebablasan dan tidur berlebihan! Batasi jam tidur siang agar kamu tidak begadang malamnya!"
    ]

    pesan_pas = "Salut! Jam tidurmu sudah ideal, tandanya kamu benar-benar menghargai dirimu sendiri!"
    return pesan_kurang, pesan_lebih, pesan_pas


def hitung_lama_tidur(jam_tidur, jam_bangun):
    # tidur lewat tengah malam
    if jam_bangun < jam_tidur:
        return (24 - jam_tidur) + jam_bangun
    else:
        return jam_bangun - jam_tidur


def input_data_tidur(jumlah_hari):
    data_tidur = [0] * jumlah_hari

    i = 0
    while i < jumlah_hari:
        print("Hari ke-", i + 1)
        jam_tidur = int(input("Jam tidur   : "))
        jam_bangun = int(input("Jam bangun  : "))

        data_tidur[i] = hitung_lama_tidur(jam_tidur, jam_bangun)
        i = i + 1

    return data_tidur


def analisis_tidur(data_tidur, jumlah_hari):
    pesan_kurang, pesan_lebih, pesan_pas = buat_database_pesan_tidur()

    total = 0
    i = 0
    while i < jumlah_hari:
        total = total + data_tidur[i]
        i = i + 1

    rata = total / jumlah_hari

    print("\n=== ANALISIS TIDUR 7 HARI ===")
    print("Data tidur per hari:", data_tidur)
    print("Rata-rata jam tidur:", rata)

    # kurang kalau < 7 jam, berlebih kalau > 9 jam, selain itu ideal
    if rata < 7:
        print("\nKesimpulan: Rata-rata jam tidur kamu kurang.")
        print(random.choice(pesan_kurang))
    elif rata > 9:
        print("\nKesimpulan: Rata-rata jam tidur kamu berlebihan.")
        print(random.choice(pesan_lebih))
    else:
        print("\nKesimpulan: Rata-rata jam tidur kamu ideal.")
        print(pesan_pas)
