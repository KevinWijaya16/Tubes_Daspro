# jumKamar: var. utk menyimpan jumlah total kamar hotel(int)
# kolomPesanan: var. utk menyimpan jumlah kolom data pesanan(int)
# jumPesanan: var. utk menyimpan jumlah pesanan yang tercatat(int)
# maxPesanan: var. utk menyimpan kapasitas maksimum pesanan(int)
# noKamar: var. utk array nomor kamar
# tipeKamar: var. utk array tipe kamar
# hrgKamar: var. utk array harga sewa kamar per malam
# statusKamar: var. utk array status ketersediaan kamar
# pesanan: var. utk array 2 dimensi data pesanan

jumKamar= 10
kolomPesanan= 8
noKamar= [101, 102, 103, 201, 202, 203, 301, 302, 401, 402]
tipeKamar= ['Standar', 'Standar', 'Standar', 'Deluxe', 'Deluxe', 'Deluxe', 'Suite', 'Suite', 'Presiden', 'Presiden']
hrgKamar= [250000, 250000, 250000, 400000, 400000, 400000, 750000, 750000, 1500000, 1500000]
statusKamar= ['Tersedia']*jumKamar
maxPesanan= 10
pesanan= [[None]* kolomPesanan for i in range(maxPesanan)]
jumPesanan= 0

# thn: var. param utk menyimpan tahun yang diperiksa(int)
# kabisat: var. utk menyimpan hasil pengecekan tahun kabisat(boolean)
def cekKabisat(thn):
    kabisat= (thn % 400 == 0) or (thn % 4 == 0 and thn % 100 != 0)
    return kabisat

# bln: var. param utk menyimpan bulan ke-1 sampai 12(int)
# thn: var. param utk menyimpan tahun(int)
# hari: var. utk menyimpan jumlah hari dalam bulan(int)
def getHariBulan(bln,thn):
    hari= 31
    if(bln == 2):
        if(cekKabisat(thn)):
            hari= 29
        else:
            hari= 28
    elif(bln == 4) or (bln == 6) or (bln == 9) or (bln == 11):
        hari= 30
    return hari

# berhasil: var. utk kondisi awal saat login(boolean)
# user: var. utk input username(str)
# pw: var. utk input password(int)
def login():
    berhasil= False
    print('========================================')
    print('        LOGIN HOTEL BUMI KENCANA        ')
    print('========================================')
    while(berhasil== False):
        user= str(input('Username: '))
        pw= int(input('Password: '))
        if(user == 'admin') and (pw == 1234):
            berhasil= True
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

# no: var. param utk menyimpan no kamar yang dicari(int)
def cariIndeksKamar(no):
    for i in range(0,jumKamar,1):
        if(noKamar[i] == no):
            return i
    return None

def lihatKamar():
    print('No   | Tipe     | Harga   | Status')
    print('-----|----------|---------|----------')
    for i in range(0,jumKamar,1):
        print(f'{noKamar[i]}  | {tipeKamar[i]}  | {hrgKamar[i]} | {statusKamar[i]}')

# no: var. utk input no kamar yang dipesan(int)
# indeks: var. utk menyimpan indeks kamar hasil pencarian(int)
# nama: var. utk input nama(str)
# hp: var. utk input nomor hp(str)
# thnIN: var. utk input tahun checkin(int)
# blnIN: var. utk input bulan checkin(int)
# maksHari: var. utk menyimpan jumlah hari maksimal bulan dan tahun check-in(int)
# tglIN: var. utk input tanggal checkin(int)
# malam: var. utk input lama menginap(int)
# tglOUT: var. utk menyimpan hasil hitung tanggal check-out(int)
# blnOUT: var. utk menyimpan hasil hitung bulan check-out(int)
# thnOUT: var. utk menyimpan hasil hitung tahun check-out(int)
# strIN: var. utk menyimpan tanggal check-in terformat(str)
# strOUT: var. utk menyimpan tanggal check-out terformat(str)
# total: var. utk menyimpan total biaya inap(int)
def pesanKamar():
    global jumPesanan

    if(jumPesanan >= maxPesanan):
        print('Kapasitas pesanan penuh!')
        return

    lihatKamar()
    no= int(input('Masukkan nomor kamar: '))
    indeks= cariIndeksKamar(no)

    if(indeks == None) or (statusKamar[indeks] == 'Dipesan'):
        print('Kamar tidak ditemukan atau sedang dipesan!')
        return

    nama= str(input('Nama Lengkap: '))
    hp= str(input('Nomor HP: '))

    thnIN= int(input('Tahun Check-in (contoh 2026): '))
    while(thnIN < 1):
        print('Tahun tidak valid!')
        thnIN= int(input('Tahun Check-in (contoh 2026): '))

    blnIN= int(input('Bulan Check-in (1-12): '))
    while(blnIN < 1) or (blnIN > 12):
        print('Bulan harus antara 1 sampai 12!')
        blnIN= int(input('Bulan Check-in (1-12): '))

    maksHari= getHariBulan(blnIN, thnIN)

    tglIN= int(input(f'Tanggal Check-in (1-{maksHari}): '))
    while(tglIN < 1) or (tglIN > maksHari):
        print(f'Tanggal tidak valid! Bulan {blnIN} tahun {thnIN} maksimal tanggal {maksHari}.')
        tglIN= int(input(f'Tanggal Check-in (1-{maksHari}): '))

    malam= int(input('Lama menginap (malam): '))
    while(malam <= 0):
        print('Lama menginap minimal 1 malam!')
        malam= int(input('Lama menginap (malam): '))

    tglOUT= tglIN+malam
    blnOUT= blnIN
    thnOUT= thnIN

    while(tglOUT > getHariBulan(blnOUT,thnOUT)):
        tglOUT -= getHariBulan(blnOUT,thnOUT)
        blnOUT += 1
        if(blnOUT > 12):
            blnOUT= 1
            thnOUT += 1

    strIN= f'{tglIN}-{blnIN}-{thnIN}'
    strOUT= f'{tglOUT}-{blnOUT}-{thnOUT}'
    print(f'Tanggal Check-out otomatis: {strOUT}')

    total= hrgKamar[indeks]*malam

    pesanan[jumPesanan][0]= no
    pesanan[jumPesanan][1]= nama
    pesanan[jumPesanan][2]= hp
    pesanan[jumPesanan][3]= strIN
    pesanan[jumPesanan][4]= strOUT
    pesanan[jumPesanan][5]= malam
    pesanan[jumPesanan][6]= total
    pesanan[jumPesanan][7]= 'Aktif'
    statusKamar[indeks]= 'Dipesan'
    jumPesanan += 1

    print(f'Pemesanan berhasil! Total biaya: {total}')

# N: parameter utk jumlah pesanan tercatat(int)
# pilih: var. utk input pilihan kondisi pengurutan(int)
# imax: var. indeks posisi data terpilih pada sisa array(int)
# tem: var. utk menampung hasil menukar satu baris data pesanan
def maxSortPesanan(N):
    print('1. Urutkan No. Kamar (Terkecil)')
    print('2. Urutkan Total Biaya (Tertinggi)')
    pilih= int(input('Pilih urutan: '))

    if(pilih != 1) and (pilih != 2):
        print('Pilihan urutan tidak tersedia.')
        return

    for p in range(0,N-1,1):
        imax= p
        for i in range(p+1,N,1):
            if(pilih == 1):
                if(pesanan[i][0] < pesanan[imax][0]):
                    imax= i
            if(pilih == 2):
                if(pesanan[i][6] > pesanan[imax][6]):
                    imax= i
        tem= pesanan[p]
        pesanan[p]= pesanan[imax]
        pesanan[imax]= tem
    return

def lihatSemuaPesanan():
    print('--- DAFTAR SEMUA PESANAN ---')
    if(jumPesanan == 0):
        print('Belum ada pesanan.')
        return
    
    maxSortPesanan(jumPesanan)
    
    for i in range(0,jumPesanan,1):
        print(f'Kamar: {pesanan[i][0]} | Nama: {pesanan[i][1]} | HP: {pesanan[i][2]} | In: {pesanan[i][3]} | Out: {pesanan[i][4]} | {pesanan[i][5]} malam | Total: {pesanan[i][6]} | Status: {pesanan[i][7]}')

# no: var. utk input no kamar pesanan yang dicari(int)
# ketemu: var. utk kondisi awal jika pesanan ditemukan(boolean)
def cariPesanan():
    print('--- CARI PESANAN ---')
    if(jumPesanan == 0):
        print('Belum ada pesanan.')
        return

    no= int(input('Masukkan nomor kamar: '))
    ketemu= False
    for i in range(0,jumPesanan,1):
        if(pesanan[i][0] == no):
            print(f'Kamar: {pesanan[i][0]} | Nama: {pesanan[i][1]} | HP: {pesanan[i][2]} | In: {pesanan[i][3]} | Out: {pesanan[i][4]} | {pesanan[i][5]} malam | Total: {pesanan[i][6]} | Status: {pesanan[i][7]}')
            ketemu= True
    if(ketemu == False):
        print(f'Pesanan untuk kamar {no} tidak ditemukan.')

# no: var. utk input no kamar yang pesanannya dibatalkan(int)
# ketemu: var. utk kondisi jika pesanan aktif ditemukan(boolean)
# indeks: var. utk menyimpan indeks kamar yang statusnya dikembalikan(int)
def batalkanPesanan():
    print('--- BATALKAN PESANAN ---')
    no= int(input('Masukkan nomor kamar yang dibatalkan: '))
    ketemu= False
    for i in range(0,jumPesanan,1):
        if(pesanan[i][0] == no) and (pesanan[i][7] == 'Aktif'):
            pesanan[i][7]= 'Dibatalkan'
            indeks= cariIndeksKamar(no)
            if(indeks != None):
                statusKamar[indeks]= 'Tersedia'
            ketemu= True
            print(f'Pesanan kamar {no} berhasil dibatalkan.')
    if(ketemu == False):
        print(f'Pesanan aktif untuk kamar {no} tidak ditemukan.')

# Kamus Data
# jalan: var. utk mengontrol perulangan menu utama(boolean)
# pilih: var. utk input pilihan menu(int)
def main():
    if(login() == True):
        jalan= False
        while(jalan== False):
            tampilMenu()
            pilih= int(input('Pilih Menu: '))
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
                jalan= True
            else:
                print('Pilihan tidak tersedia.')
    return
if __name__== '__main__':
    main()