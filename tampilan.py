from data_mobil import mobil

def tampilkan_mobil():
    print("\n=== DAFTAR MOBIL RENTAL ===")
    print("Kode\tNama Mobil\tHarga/Hari\tStatus")
    for kode, info in mobil.items():
        print(f"{kode}\t{info['nama']}\tRp{info['harga']}\t{info['status']}")
