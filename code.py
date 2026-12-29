kamar = {
    # ceritanya lantai 1 - Standar
    "101": ["Standar", 250000, "Tersedia"],
    "102": ["Standar", 250000, "Tersedia"],
    "103": ["Standar", 250000, "Tersedia"],
    "104": ["Standar", 250000, "Tersedia"],
    "105": ["Standar", 250000, "Tersedia"],
    
    # ceritanya lantai 2 - Deluxe
    "201": ["Deluxe", 400000, "Tersedia"],
    "202": ["Deluxe", 400000, "Tersedia"],
    "203": ["Deluxe", 400000, "Tersedia"],
    "204": ["Deluxe", 400000, "Tersedia"],
    "205": ["Deluxe", 400000, "Tersedia"],
    "206": ["Deluxe", 400000, "Tersedia"],
    "207": ["Deluxe", 400000, "Tersedia"],
    
    # ceritanya lantai 3 - Suite
    "301": ["Suite", 750000, "Tersedia"],
    "302": ["Suite", 750000, "Tersedia"],
    "303": ["Suite", 750000, "Tersedia"],
    "304": ["Suite", 750000, "Tersedia"],
    
    # ceritanya lantai 4 - Presiden
    "401": ["Presiden", 1500000, "Tersedia"],
    "402": ["Presiden", 1500000, "Tersedia"],
    "403": ["Presiden", 1500000, "Tersedia"]
}

daftar_pesanan = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
jumlah_pesanan = 0

def tampilMenu():
    print("")
    print("========================================")
    print("        HOTEL BUMI KENCANA              ")
    print("========================================")
    print("1. Lihat Ketersediaan Kamar")
    print("2. Pesan Kamar")
    print("3. Lihat Semua Pesanan")
    print("4. Cari Pesanan")
    print("5. Batalkan Pesanan")
    print("6. Keluar")
    print("========================================")

def lihatKamar():
    print("")
    print("========================================")
    print("       DAFTAR KAMAR HOTEL               ")
    print("========================================")
    print("No    | Tipe      | Harga      | Status")
    print("------|-----------|------------|---------")
    for nomor, info in kamar.items():
        tipe = info[0]
        harga = info[1]
        status = info[2]
        print(nomor, " | ", tipe, " | ", harga, " | ", status)
    print("========================================")

def pesanKamar():
    global jumlah_pesanan
    
    print("")
    print("========================================")
    print("          PESANAN KAMAR                 ")
    print("========================================")
    
    lihatKamar()
    
    nomor_kamar = input("Masukkan nomor kamar: ")
    
    if nomor_kamar not in kamar:
        print("Kamar tidak ditemukan!")
        return
    
    if kamar[nomor_kamar][2] == "Dipesan":
        print("Maaf, kamar ini sudah dipesan!")
        return
    
    nama = input("Nama Lengkap: ")
    hp = input("Nomor HP: ")
    tgl_masuk = input("Tanggal Check-in: ")
    tgl_keluar = input("Tanggal Check-out: ")
    
    daftar_pesanan[jumlah_pesanan] = {
        "kamar": nomor_kamar,
        "nama": nama,
        "hp": hp,
        "masuk": tgl_masuk,
        "keluar": tgl_keluar
    }
    
    jumlah_pesanan = jumlah_pesanan + 1
    kamar[nomor_kamar][2] = "Dipesan"
    
    print("")
    print("Pemesanan Berhasil!")
    print("Kamar:", nomor_kamar)
    print("Atas Nama:", nama)
    print("Terima kasih!")

def main():
    while True:
        tampilMenu()
        pilih = input("Pilih Menu: ")
        
        if pilih == "1":
            lihatKamar()
        elif pilih == "2":
            pesanKamar()
        elif pilih == "6":
            print("Terima kasih! Sampai jumpa.")
            break
        else:
            print("Pilihan tidak tersedia.")
    return
if __name__ == "__main__":
    main()