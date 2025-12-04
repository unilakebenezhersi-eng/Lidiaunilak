from data_mobil import mobil

def sewa(kode, hari):
    if mobil[kode]["status"] == "tersedia":
        mobil[kode]["status"] = "disewa"
        total = mobil[kode]["harga"] * hari
        return total
    else:
        return None

def kembalikan(kode):
    mobil[kode]["status"] = "tersedia"
