class SaldoTidakCukupError(Exception):
    pass

class Rekening:
    def __init__(self, nama, saldo):
        self.nama = nama
        self.saldo = saldo

    def tarik_tunai(self, jumlah):
        if jumlah <= 0:
            raise ValueError(
                "Jumlah penarikan harus lebih dari nol."
            )

        if jumlah > self.saldo:
            raise SaldoTidakCukupError(
                "Saldo tidak mencukupi."
            )

        self.saldo -= jumlah

        return self.saldo

rekening = Rekening("Andi", 500000)

try:
    saldo_akhir = rekening.tarik_tunai(700000)
    print("Saldo akhir:", saldo_akhir)

except SaldoTidakCukupError as error:
    print("Transaksi gagal:", error)

except ValueError as error:
    print("Input tidak valid:", error)
