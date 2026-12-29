jumlah_kamar = 20

nomor_kamar = ["101", "102", "103", "104", "105",
               "201", "202", "203", "204", "205", "206", "207",
               "301", "302", "303", "304",
               "401", "402", "403"]

tipe_kamar  = ["Standar", "Standar", "Standar", "Standar", "Standar",
               "Deluxe", "Deluxe", "Deluxe", "Deluxe", "Deluxe", "Deluxe", "Deluxe",
               "Suite", "Suite", "Suite", "Suite",
               "Presiden", "Presiden", "Presiden"]

harga_kamar = [250000, 250000, 250000, 250000, 250000,
               400000, 400000, 400000, 400000, 400000, 400000, 400000,
               750000, 750000, 750000, 750000,
               1500000, 1500000, 1500000]

status_kamar = ["Tersedia", "Tersedia", "Tersedia", "Tersedia", "Tersedia",
                "Tersedia", "Tersedia", "Tersedia", "Tersedia", "Tersedia", "Tersedia", "Tersedia",
                "Tersedia", "Tersedia", "Tersedia", "Tersedia",
                "Tersedia", "Tersedia", "Tersedia"]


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
    
    i = 0
    while i < jumlah_kamar:
        print(nomor_kamar[i], " | ", tipe_kamar[i], " | ", harga_kamar[i], " | ", status_kamar[i])
        i = i + 1
        
    print("========================================")

def pesanKamar():
    global jumlah_pesanan
    
    print("")
    print("========================================")
    print("          PESANAN KAMAR                 ")
    print("========================================")
    
    lihatKamar()
    
    cari_nomor = input("Masukkan nomor kamar: ")
    
    # Cari indeks kamar
    indeks = -1
    i = 0
    while i < jumlah_kamar:
        if nomor_kamar[i] == cari_nomor:
            indeks = i
        i = i + 1
    
    if indeks == -1:
        print("Kamar tidak ditemukan!")
        return
    
    if status_kamar[indeks] == "Dipesan":
        print("Maaf, kamar ini sudah dipesan!")
        return
    
    nama = input("Nama Lengkap: ")
    hp = input("Nomor HP: ")
    tgl_masuk = input("Tanggal Check-in: ")
    tgl_keluar = input("Tanggal Check-out: ")
    
    daftar_pesanan[jumlah_pesanan] = {
        "kamar": cari_nomor,
        "nama": nama,
        "hp": hp,
        "masuk": tgl_masuk,
        "keluar": tgl_keluar
    }
    
    jumlah_pesanan = jumlah_pesanan + 1
    status_kamar[indeks] = "Dipesan"
    
    print("")
    print("Pemesanan Berhasil!")
    print("Kamar:", cari_nomor)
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
