'''
=============================================
Program : Simulasi Pengambil Keputusan Harian
Praktikum Kecerdasan Buatan - Pertemuan 1
=============================================
'''

import random    
from datetime import datetime

def tampilkan_judul():
    print("=" * 45)
    print("     Simulasi Pengambil Keputusan Harian")
    print("=" * 45)

def minta_jumlah_pilihan():
    while True:
        jumlah = input("\nBerapa pilihan yang ingin kamu masukkan? ")

        if not jumlah.isdigit():
            print("Input tidak valid. Masukkan angka.")
        elif int(jumlah) < 2:
            print("Minimal harus 2 pilihan. Coba lagi.")
        elif int(jumlah) > 10:
            print("Maksimal 10 pilihan. Coba lagi.")
        else:
            return int(jumlah)

def minta_pilihan(jumlah):
    pilihan = []

    for i in range(1, jumlah + 1):
        while True:
            item = input(f"Masukkan pilihan ke-{i}: ").strip()   #strip() untuk menghapus spasi di awal dan akhir teks

            if item == "":
                print("Pilihan tidak boleh kosong. Silakan isi kembali.")
            else:
                pilihan.append(item)
                break
    return pilihan

def proses_keputusan(pilihan):
    import time
    print("\nMemproses keputusan", end="")   #end="" agar teks tidak pindah baris setelahnya

    for _ in range(3):
        print(".", end="", flush=True)   #flush=True untuk memastikan titik langsung muncul di layar
        time.sleep(0.5)

    keputusan = random.choice(pilihan)

    waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")   #strftime (string format time) u/ mengubah waktu menjadi string dengan format tertentu

    print("\n")
    print("-" * 48)
    print(f"  Keputusan yang dipilih : {keputusan}")
    print(f"  Waktu keputusan        : {waktu}")
    print("-" * 48)

def tampilkan_semua_pilihan(pilihan):
    print("\nDaftar pilihan kamu:")

    for i, item in enumerate(pilihan, start=1):   #enumerate untuk memberikan nomor urut pada setiap item dalam list pilihan, dimulai dari 1
        print(f"  {i}. {item}")

def tanya_ulangi():
    while True:
        jawab = input("\nIngin membuat keputusan lagi? (ya/tidak): ").strip().lower()

        if jawab == "ya":
            return True
        elif jawab == "tidak":
            return False
        else:
            print("Jawaban tidak valid. Ketik 'ya' atau 'tidak'.")

# ==============
# PROGRAM UTAMA
# ==============

tampilkan_judul()

ulangi = True
while ulangi:
    jumlah_pilihan = minta_jumlah_pilihan()
    pilihan = minta_pilihan(jumlah_pilihan)

    tampilkan_semua_pilihan(pilihan)
    proses_keputusan(pilihan)

    ulangi = tanya_ulangi()

print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")