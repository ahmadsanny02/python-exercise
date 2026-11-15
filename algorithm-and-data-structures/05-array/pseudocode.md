# Matrix Operations Pseudocode (Based on main1.py)

## Constants
```plaintext
CONSTANT
    MAKS_BARIS <- 10
    MAKS_KOLOM <- 10
```

---

## Functions & Procedures

### 1. `MenuPilihan()`
```plaintext
FUNCTION MenuPilihan() -> Integer
    PRINT "1. Penjumlahan Dua Matriks"
    PRINT "2. Matriks Transpose"
    PRINT "3. Perkalian Dua Matriks"
    PRINT "0. Keluar"
    PRINT NewLine
    READ choice
    RETURN choice
END FUNCTION
```

### 2. `PenciptaanMatriks(matrix)`
```plaintext
PROCEDURE PenciptaanMatriks(matrix)
    FOR i <- 0 TO MAKS_KOLOM - 1 DO
        matrix[i] <- array of size MAKS_KOLOM initialized with 0
    END FOR
END PROCEDURE
```

### 3. `TampilMatriks(matrix, rows, cols)`
```plaintext
PROCEDURE TampilMatriks(matrix, rows, cols)
    PRINT "Matriks Berordo " + rows + " x " + cols
    PRINT "--------------------------"
    FOR i <- 0 TO rows - 1 DO
        FOR j <- 0 TO cols - 1 DO
            PRINT matrix[i][j] (without newline)
        END FOR
        PRINT NewLine
    END FOR
END PROCEDURE
```

### 4. `IsiMatriks(matrix, rows, cols)`
```plaintext
PROCEDURE IsiMatriks(matrix, rows, cols)
    FOR i <- 0 TO rows - 1 DO
        FOR j <- 0 TO cols - 1 DO
            PRINT "Index[" + i + "][" + j + "]: "
            READ element
            matrix[i][j] <- element
        END FOR
    END FOR
END PROCEDURE
```

### 5. `PenjumlahanMatriks(matrix1, matrix2, result_matrix, rows, cols)`
```plaintext
PROCEDURE PenjumlahanMatriks(matrix1, matrix2, result_matrix, rows, cols)
    FOR i <- 0 TO rows - 1 DO
        FOR j <- 0 TO cols - 1 DO
            result_matrix[i][j] <- matrix1[i][j] + matrix2[i][j]
        END FOR
    END FOR
END PROCEDURE
```

### 6. `MatriksTranspose(matrix, rows, cols)`
```plaintext
PROCEDURE MatriksTranspose(matrix, rows, cols)
    PRINT "Matriks setelah Transpose"
    FOR i <- 0 TO rows - 1 DO
        FOR j <- 0 TO cols - 1 DO
            PRINT matrix[j][i] (without newline)
        END FOR
        PRINT NewLine
    END FOR
END PROCEDURE
```

### 7. `PerkalianMatriks(matrix1, matrix2, result_matrix, rows1, cols1, cols2)`
```plaintext
PROCEDURE PerkalianMatriks(matrix1, matrix2, result_matrix, rows1, cols1, cols2)
    FOR i <- 0 TO rows1 - 1 DO
        FOR j <- 0 TO cols2 - 1 DO
            result_matrix[i][j] <- 0
            FOR k <- 0 TO cols1 - 1 DO
                result_matrix[i][j] <- result_matrix[i][j] + (matrix1[i][k] * matrix2[k][j])
            END FOR
        END FOR
    END FOR
END PROCEDURE
```

---

## Main Algorithm

```plaintext
BEGIN
    Menu <- MenuPilihan()

    WHILE Menu != 0 DO
        IF Menu == 1 THEN
            PRINT "Penjumlahan Dua Matriks"

            Initialize arrays A, B, C of size MAKS_BARIS
            CALL PenciptaanMatriks(A)
            CALL PenciptaanMatriks(B)
            CALL PenciptaanMatriks(C)

            READ JumlahBaris
            READ JumlahKolom

            PRINT "Isi Matriks A"
            CALL TampilMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Isi Matriks B"
            CALL TampilMatriks(B, JumlahBaris, JumlahKolom)

            PRINT "Mengisi Matriks A"
            CALL IsiMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Mengisi Matriks B"
            CALL IsiMatriks(B, JumlahBaris, JumlahKolom)

            PRINT "Matriks A"
            CALL TampilMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Matriks B"
            CALL TampilMatriks(B, JumlahBaris, JumlahKolom)

            CALL PenjumlahanMatriks(A, B, C, JumlahBaris, JumlahKolom)
            PRINT "Hasil Penjumlahan Matriks A dan B"
            CALL TampilMatriks(C, JumlahBaris, JumlahKolom)

        ELSE IF Menu == 2 THEN
            PRINT "Matriks Transpose"

            Initialize array A of size MAKS_BARIS
            CALL PenciptaanMatriks(A)

            READ JumlahBaris
            READ JumlahKolom

            PRINT "Matriks A"
            CALL TampilMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Isi Matriks A"
            CALL TampilMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Mengisi Matriks A"
            CALL IsiMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Matriks A"
            CALL TampilMatriks(A, JumlahBaris, JumlahKolom)

            CALL MatriksTranspose(A, JumlahBaris, JumlahKolom)

        ELSE IF Menu == 3 THEN
            PRINT "Perkalian Dua Matriks"

            Initialize arrays A, B, C of size MAKS_BARIS
            CALL PenciptaanMatriks(A)
            CALL PenciptaanMatriks(B)
            CALL PenciptaanMatriks(C)

            READ JumlahBaris
            READ JumlahKolom
            PRINT "Banyak Baris Matriks Kedua: " + JumlahKolom
            READ JumlahKolomKedua

            PRINT "Mengisi Matriks A"
            CALL IsiMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Mengisi Matriks B"
            CALL IsiMatriks(B, JumlahKolom, JumlahKolomKedua)

            PRINT "Matriks A"
            CALL TampilMatriks(A, JumlahBaris, JumlahKolom)

            PRINT "Matriks B"
            CALL TampilMatriks(B, JumlahKolom, JumlahKolomKedua)

            CALL PerkalianMatriks(A, B, C, JumlahBaris, JumlahKolom, JumlahKolomKedua)
            PRINT "Matriks Hasil Perkalian A dan B"
            CALL TampilMatriks(C, JumlahKolom, JumlahKolomKedua)

        ELSE
            PRINT "Menu Pilihan Salah"
        END IF

        PRINT NewLine
        Menu <- MenuPilihan()
    END WHILE
END
```
