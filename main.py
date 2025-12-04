from tampilan import tampilkan_mobil
from data_mobil import cek_ketersediaan
from transaksi import sewa, kembalikan

if __name__ == "__main__":
    while True:
        print("\nMenu Rental Mobil:")
        print("1. Lihat daftar mobil")
        print("2. Sewa mobil")
        print("3. Kembalikan mobil")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_mobil()

        elif pilihan == "2":
            tampilkan_mobil()
            kode = input("Masukkan kode mobil yang ingin disewa: ")
            data = cek_ketersediaan(kode)

            if data and data["status"] == "tersedia":
                hari = int(input("Berapa hari sewa: "))
                total = sewa(kode, hari)
                print(f"Mobil berhasil disewa. Total biaya: Rp{total}")
            else:
                print("Mobil tidak tersedia atau kode salah!")

        elif pilihan == "3":
            kode = input("Masukkan kode mobil yang dikembalikan: ")
            kembalikan(kode)
            print("Mobil berhasil dikembalikan!")

        elif pilihan == "0":
            print("Terima kasih telah menggunakan layanan rental.")
            break

        else:
            print("Pilihan menu tidak valid!")
