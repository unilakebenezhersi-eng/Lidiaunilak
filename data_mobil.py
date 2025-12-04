mobil = {
    "M01": {"nama": "Avanza", "harga": 350000, "status": "tersedia"},
    "M02": {"nama": "Xenia", "harga": 330000, "status": "tersedia"},
    "M03": {"nama": "Fortuner", "harga": 900000, "status": "tersedia"},
    "M04": {"nama": "Alphard", "harga": 1500000, "status": "tersedia"},
}

def cek_ketersediaan(kode):
    return mobil.get(kode, None)
