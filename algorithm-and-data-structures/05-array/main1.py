# NIM: 10126905
# Nama: Ahmad Sani Jabarulloh
# Kelas: IF-7/SI/I

MAKS_BARIS = 10
MAKS_KOLOM = 10

def MenuPilihan():
    print("1. Penjumlahan Dua Matriks")
    print("2. Matriks Transpose")
    print("3. Perkalian Dua Matriks")
    print("0. Keluar")

    print("\n")
    return int(input("Pilihan Anda: "))

def PenciptaanMatriks(matriks):
    for i in range(MAKS_KOLOM):
        matriks[i] = [0] * MAKS_KOLOM

def TampilMatriks(matriks, baris, kolom):
    print(f"Matriks Berordo {baris} x {kolom}")
    print("--------------------------")
    for i in range(baris):
        for j in range(kolom):
            print(matriks[i][j], end=" ")
        print()

def IsiMatriks(matriks, baris, kolom):
    for i in range(baris):
        for j in range(kolom):
            elemen = int(input(f"Index[{i}][{j}]: "))
            matriks[i][j] = elemen

def PenjumlahanMatriks(matriks1, matriks2, matriks_hasil, baris, kolom):
    for i in range(baris):
        for j in range(kolom):
            matriks_hasil[i][j] = matriks1[i][j] + matriks2[i][j]


def MatriksTranspose(matriks, baris, kolom):
    print("Matriks setelah Transpose")

    for i in range(baris):
        for j in range(kolom):
            print(matriks[j][i], end=" ")
        print()

def PerkalianMatriks(matriks1, matriks2, matriks_hasil, baris1, kolom1, kolom2):
    for i in range(baris1):
        for j in range(kolom2):
            matriks_hasil[i][j] = 0
            for k in range(kolom1):
                matriks_hasil[i][j] += matriks1[i][k] * matriks2[k][j]

Menu = MenuPilihan()

while Menu != 0:
    if Menu == 1:
        print("Penjumlahan Dua Matriks")

        A = [0] * MAKS_BARIS
        B = [0] * MAKS_BARIS
        C = [0] * MAKS_BARIS

        PenciptaanMatriks(A)
        PenciptaanMatriks(B)
        PenciptaanMatriks(C)

        print("\n")

        JumlahBaris = int(input("Banyak Baris: "))
        JumlahKolom = int(input("Banyak Kolom: "))

        print("\n")

        print("Isi Matriks A")
        TampilMatriks(A, JumlahBaris, JumlahKolom)

        print("\n")

        print("Isi Matriks B")
        TampilMatriks(B, JumlahBaris, JumlahKolom)

        print("\n")

        print("Mengisi Matriks A")
        IsiMatriks(A, JumlahBaris, JumlahKolom)

        print("\n")

        print("Mengisi Matriks B")
        IsiMatriks(B, JumlahBaris, JumlahKolom)

        print("\n")

        print("Matriks A")
        TampilMatriks(A, JumlahBaris, JumlahKolom)

        print("\n")

        print("Matriks B")
        TampilMatriks(B, JumlahBaris, JumlahKolom)

        print("\n")

        PenjumlahanMatriks(A, B, C, JumlahBaris, JumlahKolom)
        print("Hasil Penjumlahan Matriks A dan B")
        TampilMatriks(C, JumlahBaris, JumlahKolom)
    elif Menu == 2:
        print("Matriks Transpose")

        A = [0] * MAKS_BARIS
        PenciptaanMatriks(A)

        print("\n")

        JumlahBaris = int(input("Banyak Baris: "))
        JumlahKolom = int(input("Banyak Kolom: "))

        print("\n")

        print("Matriks A")
        TampilMatriks(A, JumlahBaris, JumlahKolom)

        print("\n")

        print("Isi Matriks A")
        TampilMatriks(A, JumlahBaris, JumlahKolom)

        print("\n")

        print("Mengisi Matriks A")
        IsiMatriks(A, JumlahBaris, JumlahKolom)

        print("\n")

        print("Matriks A")
        TampilMatriks(A, JumlahBaris, JumlahKolom)

        print("\n")

        MatriksTranspose(A, JumlahBaris, JumlahKolom)
    elif Menu == 3:
        print("Perkalian Dua Matriks")

        A = [0] * MAKS_BARIS
        B = [0] * MAKS_BARIS
        C = [0] * MAKS_BARIS

        PenciptaanMatriks(A)
        PenciptaanMatriks(B)
        PenciptaanMatriks(C)

        JumlahBaris = int(input("Banyak Baris Matriks Pertama: "))
        JumlahKolom = int(input("Banyak Kolom Matriks Pertama: "))
        print(f"Banyak Baris Matriks Kedua: {JumlahKolom}")
        JumlahKolomKedua = int(input("Banyak Kolom Matriks Kedua: "))
        print("\n")

        print("Mengisi Matriks A")
        IsiMatriks(A, JumlahBaris, JumlahKolom)
        print("\n")


        print("Mengisi Matriks B")
        IsiMatriks(B, JumlahKolom, JumlahKolomKedua)
        print("\n")


        print("Matriks A")
        TampilMatriks(A, JumlahBaris, JumlahKolom)

        print("Matriks B")
        TampilMatriks(B, JumlahKolom, JumlahKolomKedua)
        print("\n")

        PerkalianMatriks(A, B, C, JumlahBaris, JumlahKolom, JumlahKolomKedua)
        print("Matriks Hasil Perkalian A dan B")
        TampilMatriks(C, JumlahKolom, JumlahKolomKedua)
    else:
        print("Menu Pilihan Salah")

    print("\n")
    Menu = MenuPilihan()