# File: HotelBumiKencana.py
# Penulis: Kevin Wijaya (2572047)
# Tujuan Program: Sistem Reservasi Hotel Bumi Kencana (Sesuai Materi DP)

# Kamus Data Global
# jumKamar: banyaknya kamar hotel (int)
# noKamar, tipeKamar, statusKamar: array data kamar (array of string)
# hrgKamar: array harga per malam (array of int)
# maxPesanan: batas maksimal pesanan (int)
# pesanan_*: array paralel penyimpan data pesanan
# jumPesanan: banyaknya pesanan yang masuk (int)

jumKamar = 10

noKamar = [101, 102, 103, 201, 202, 203, 301, 302, 401, 402]
tipeKamar = ['Standar', 'Standar', 'Standar', 'Deluxe', 'Deluxe', 'Deluxe', 'Suite', 'Suite', 'Presiden', 'Presiden']
hrgKamar = [250000, 250000, 250000, 400000, 400000, 400000, 750000, 750000, 1500000, 1500000]
statusKamar = ['Tersedia'] * jumKamar

maxPesanan = 10
pesananKamar = [None] * maxPesanan
pesananNama = [None] * maxPesanan
pesananHP = [None] * maxPesanan
pesananMsk = [None] * maxPesanan
pesananKlr = [None] * maxPesanan
pesananMalam = [None] * maxPesanan
pesananTotal = [None] * maxPesanan
statusPesanan = [None] * maxPesanan
jumPesanan = 0


def cekKabisat(thn):
    return (thn % 400 == 0) or ((thn % 4 == 0) and (thn % 100 != 0))


def getHariBulan(bln, thn):
    hariBulan = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if bln == 2 and cekKabisat(thn):
        return 29
    return hariBulan[bln - 1]


def login():
    berhasil = False
    print('========================================')
    print('        LOGIN HOTEL BUMI KENCANA        ')
    print('========================================')
    while(berhasil == False):
        user = str(input('Username: '))
        pw = input('Password: ')
        if(user == 'admin') and (pw == '1234'):
            berhasil = True
            print('Login berhasil!')
        else:
            print('Username atau password salah. Coba lagi.')
    return berhasil


def tampilMenu():
    print('========================================')
    print('        HOTEL BUMI KENCANA              ')
    print('========================================')
    print('1. Lihat ketersediaan kamar')
    print('2. Pesan kamar')
    print('3. Lihat semua pesanan')
    print('4. Cari pesanan')
    print('5. Batalkan pesanan')
    print('6. Keluar')
    print('========================================')


def cariIndeksKamar(no):
    for i in range(0, jumKamar, 1):
        if(noKamar[i] == no):
            return i
    return -1


def lihatKamar():
    print('No   | Tipe     | Harga   | Status')
    print('-----|----------|---------|----------')
    for i in range(0, jumKamar, 1):
        print(f'{noKamar[i]}  | {tipeKamar[i]}  | {hrgKamar[i]} | {statusKamar[i]}')


def pesanKamar():
    global jumPesanan

    if(jumPesanan >= maxPesanan):
        print('Kapasitas pesanan penuh!')
        return

    lihatKamar()
    no = int(input('Masukkan nomor kamar: '))
    indeks = cariIndeksKamar(no)

    if(indeks == -1):
        print('Kamar tidak ditemukan!')
        return
    if(statusKamar[indeks] == 'Dipesan'):
        print('Maaf, kamar sudah dipesan!')
        return

    nama = str(input('Nama Lengkap: '))
    hp = str(input('Nomor HP: '))

    thn_in = int(input('Tahun Check-in (contoh 2026): '))
    while(thn_in < 1):
        print('Tahun tidak valid!')
        thn_in = int(input('Tahun Check-in (contoh 2026): '))

    bln_in = int(input('Bulan Check-in (1-12): '))
    while(bln_in < 1) or (bln_in > 12):
        print('Bulan harus antara 1 sampai 12!')
        bln_in = int(input('Bulan Check-in (1-12): '))

    maksHari = getHariBulan(bln_in, thn_in)
    tgl_in = int(input(f'Tanggal Check-in (1-{maksHari}): '))
    while(tgl_in < 1) or (tgl_in > maksHari):
        print(f'Tanggal tidak valid! Bulan {bln_in} tahun {thn_in} maksimal tanggal {maksHari}.')
        tgl_in = int(input(f'Tanggal Check-in (1-{maksHari}): '))

    malam = int(input('Lama menginap (malam): '))
    while(malam <= 0):
        print('Lama menginap minimal 1 malam!')
        malam = int(input('Lama menginap (malam): '))

    tgl_out = tgl_in + malam
    bln_out = bln_in
    thn_out = thn_in

    while(tgl_out > getHariBulan(bln_out, thn_out)):
        tgl_out -= getHariBulan(bln_out, thn_out)
        bln_out += 1
        if(bln_out > 12):
            bln_out = 1
            thn_out += 1

    str_in = f'{tgl_in}-{bln_in}-{thn_in}'
    str_out = f'{tgl_out}-{bln_out}-{thn_out}'
    print(f'Tanggal Check-out otomatis: {str_out}')

    total = hrgKamar[indeks] * malam

    pesananKamar[jumPesanan] = no
    pesananNama[jumPesanan] = nama
    pesananHP[jumPesanan] = hp
    pesananMsk[jumPesanan] = str_in
    pesananKlr[jumPesanan] = str_out
    pesananMalam[jumPesanan] = malam
    pesananTotal[jumPesanan] = total
    statusPesanan[jumPesanan] = 'Aktif'

    statusKamar[indeks] = 'Dipesan'
    jumPesanan += 1

    print(f'Pemesanan berhasil! Total biaya: {total}')


def lihatSemuaPesanan():
    print('--- DAFTAR SEMUA PESANAN ---')
    if(jumPesanan == 0):
        print('Belum ada pesanan.')
        return

    for i in range(0, jumPesanan, 1):
        print(f'Kamar: {pesananKamar[i]} | Nama: {pesananNama[i]} | HP: {pesananHP[i]} | In: {pesananMsk[i]} | Out: {pesananKlr[i]} | {pesananMalam[i]} malam | Total: {pesananTotal[i]} | Status: {statusPesanan[i]}')


def cariPesanan():
    print('--- CARI PESANAN ---')
    nama = input('Masukkan nama tamu: ')
    ketemu = False

    for i in range(0, jumPesanan, 1):
        if(pesananNama[i] == nama):
            print(f'Kamar: {pesananKamar[i]} | Nama: {pesananNama[i]} | Total: {pesananTotal[i]} | Status: {statusPesanan[i]}')
            ketemu = True

    if(ketemu == False):
        print('Pesanan atas nama', nama, 'tidak ditemukan.')


def batalkanPesanan():
    print('--- BATALKAN PESANAN ---')
    no = int(input('Masukkan nomor kamar yang dibatalkan: '))
    ketemu = False

    for i in range(0, jumPesanan, 1):
        if(pesananKamar[i] == no) and (statusPesanan[i] == 'Aktif'):
            statusPesanan[i] = 'Dibatalkan'
            indeks = cariIndeksKamar(no)
            if(indeks != -1):
                statusKamar[indeks] = 'Tersedia'
            ketemu = True
            print(f'Pesanan kamar {no} berhasil dibatalkan.')

    if(ketemu == False):
        print(f'Pesanan aktif untuk kamar {no} tidak ditemukan.')


def main():
    if(login() == True):
        jalan = False
        while(jalan == False):
            tampilMenu()
            pilih = int(input('Pilih Menu: '))

            if(pilih == 1):
                lihatKamar()
            elif(pilih == 2):
                pesanKamar()
            elif(pilih == 3):
                lihatSemuaPesanan()
            elif(pilih == 4):
                cariPesanan()
            elif(pilih == 5):
                batalkanPesanan()
            elif(pilih == 6):
                print('Terima kasih! Sampai jumpa.')
                jalan = True
            else:
                print('Pilihan tidak tersedia.')
    return


if __name__ == '__main__':
    main()