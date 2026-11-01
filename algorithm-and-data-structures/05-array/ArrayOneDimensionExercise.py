import os

MAKSANGKA = 10

def MenuPilihan():
    print('Menu Pilihan')
    print('------------')
    print('1. Isi Larik Angka')
    print('2. Tampil Larik Angka')
    print('3. Tambah Elemen Larik Angka')
    print('4. Sisip Elemen Larik Angka')
    print('5. Hapus Elemen Larik Angka')
    print('6. Angka Tertinggi dan Terendah')
    print('0. Keluar')
    try:
        return int(input('Pilihan Anda? '))
    except ValueError:
        return -1

def TampilAngka(Angka, BanyakData):
    print('Menampilkan Elemen Array Angka')
    print('------------------------------')
    print('! Indeks Ke- !  Elemen Array !')
    print('------------------------------')
    for i in range(BanyakData):
        print(f'!     {i:2}     !      {Angka[i]:3}      !')
    print('------------------------------')

def IsiAngka(Angka, BanyakData):
    for i in range(BanyakData):
        Angka[i] = int(input(f'Masukkan Angka Ke-{i+1} : '))

def TambahAngka(Angka, BanyakData, Baru):
    if BanyakData < MAKSANGKA:
        Angka[BanyakData] = Baru
        return True
    print('Array Angka Sudah Penuh')
    return False

def SisipAngka(Angka, BanyakData, PosisiSisip, Baru):
    if BanyakData >= MAKSANGKA:
        print('Array Angka Sudah Penuh')
        return False

    idx = PosisiSisip - 1
    if 0 <= idx <= BanyakData:
        i = BanyakData - 1
        while i >= idx:
            Angka[i + 1] = Angka[i]
            i -= 1
        Angka[idx] = Baru
        return True
    else:
        print('Posisi Sisip Tidak Valid')
        return False

def HapusAngka(Angka, BanyakData, PosisiHapus):
    if BanyakData <= 0:
        print('Array Angka Kosong')
        return False

    idx = PosisiHapus - 1
    if 0 <= idx < BanyakData:
        i = idx + 1
        while i < BanyakData:
            Angka[i - 1] = Angka[i]
            i += 1
        Angka[BanyakData - 1] = 0
        return True
    else:
        print('Posisi Hapus Tidak Valid')
        return False

def AngkaTertinggiTerendah(Angka, BanyakData):
    if BanyakData == 0:
        print('Array Angka Kosong')
        return

    Tertinggi = Angka[0]
    Terendah = Angka[0]
    for i in range(1, BanyakData):
        if Angka[i] > Tertinggi:
            Tertinggi = Angka[i]
        if Angka[i] < Terendah:
            Terendah = Angka[i]

    print('Angka Tertinggi :', Tertinggi)
    print('Angka Terendah  :', Terendah)

# Badan Program Utama
Angka = [0] * MAKSANGKA
BanyakData = 0

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    Menu = MenuPilihan()
    
    if Menu == 0:
        break
    elif Menu == 1:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('Menu 1 - Isi Elemen Array\n')
        banyak = int(input('Banyak Data : '))
        while banyak < 1 or banyak > MAKSANGKA:
            print(f'Harus antara 1 sampai {MAKSANGKA}. Ulangi!')
            banyak = int(input('Banyak Data : '))
        BanyakData = banyak
        IsiAngka(Angka, BanyakData)
    elif Menu == 2:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('Menu 2 - Tampil Elemen Array')
        # Tampilkan hanya data aktif (BanyakData) atau seluruh kapasitas (MAKSANGKA)
        TampilAngka(Angka, MAKSANGKA)
    elif Menu == 3:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('Menu 3 - Tambah Elemen Array')
        Baru = int(input('Masukkan Sebuah Element Angka Baru : '))
        if TambahAngka(Angka, BanyakData, Baru):
            BanyakData += 1
    elif Menu == 4:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('Menu 4 - Sisip Elemen Array')
        Baru = int(input('Masukkan Sebuah Element Angka Baru : '))
        Posisi = int(input('Angka Tersebut Akan Disisipkan Diposisi Ke : '))
        if SisipAngka(Angka, BanyakData, Posisi, Baru):
            BanyakData += 1
    elif Menu == 5:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('Menu 5 - Hapus Elemen Array')
        Posisi = int(input('Posisi elemen Angka yang akan dihapus : '))
        if HapusAngka(Angka, BanyakData, Posisi):
            BanyakData -= 1
    elif Menu == 6:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('Menu 6 - Angka Tertinggi dan Terendah\n')
        AngkaTertinggiTerendah(Angka, BanyakData)
    else:
        print('Pilihan Menu Tidak Ada')

    print()
    input('Tekan Enter untuk melanjutkan...')