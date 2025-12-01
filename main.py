from sleeping_tracker import input_data_tidur, analisis_tidur
from calorie_tracker import (
    buat_database_makanan,
    input_data_makanan,
    analisis_kalori,
    hitung_kalori_ideal
)

def main():
    jumlah_hari_tidur = 7

    history_tidur = []
    history_kalori = None  # sekarang single angka, bukan list

    daftar_nama, daftar_kalori = buat_database_makanan()

    while True:
        print("\n===== MENU =====")
        print("1. Sleeping Tracker (7 hari)")
        print("2. Calorie Tracker (1 hari)")
        print("3. Tampilkan History")
        print("4. Exit")

        pilih = int(input("Pilih menu: "))

        if pilih == 1:
            history_tidur = input_data_tidur(jumlah_hari_tidur)
            analisis_tidur(history_tidur, jumlah_hari_tidur)

        elif pilih == 2:
            print("\n=== INPUT DATA PENGGUNA ===")
            berat = float(input("Masukkan berat badan (kg): "))
            tinggi = float(input("Masukkan tinggi badan (cm): "))

            kebutuhan_ideal = hitung_kalori_ideal(berat, tinggi)
            print("\nKebutuhan kalori harian Anda:", int(kebutuhan_ideal), "kkal")

            print("\n=== INPUT MAKANAN (1 HARI) ===")
            history_kalori = input_data_makanan(daftar_nama, daftar_kalori)
            analisis_kalori(history_kalori, kebutuhan_ideal)

        elif pilih == 3:
            print("\n=== HISTORY TIDUR ===")
            print(history_tidur)

            print("\n=== HISTORY KALORI (TOTAL 1 HARI) ===")
            print(history_kalori)

        elif pilih == 4:
            print("Program selesai. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid!")

main()
