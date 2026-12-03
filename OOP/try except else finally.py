try:
    angka1 = int(input("Masukkan angka pertama: "))
    angka2 = int(input("Masukkan angka kedua: "))

    hasil = angka1 / angka2

except ValueError:
    print("Kesalahan: Input harus berupa angka.")

except ZeroDivisionError:
    print("Kesalahan: Tidak boleh membagi dengan nol.")

else:
    print("Perhitungan berhasil.")
    print("Hasil:", hasil)

finally:
    print("Program selesai dijalankan.")
