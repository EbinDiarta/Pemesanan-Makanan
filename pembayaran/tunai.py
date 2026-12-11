from services.pembayaran import Pembayaran
class Tunai(Pembayaran):
    def bayar(self):
        kembalian = 0
        try:
            id = int(input("Masukkan ID Pesanan: "))
            print("-" * 50 )
        except ValueError:
            print("Masukkan sesuai ID pesanan")
            return
        for i in self.ambil_pesanan():
            if id == i["Id_Pesanan"]:
                if i["Status_Pembayaran"] == "Lunas":
                    print("Pesanan sudah di bayar")
                    return
                
                total_harga = self.pesanan.hitung_harga(id)
                while True:
                    try:
                        uang = float(input("Masukkan uang yang dikasih: "))
                        if uang < total_harga:
                            print("Uang tidak cukup")
                            continue
                        if uang >= total_harga:
                            kembalian = uang - total_harga
                            self.transaksi_berhasil(id)
                            print(f"Harga Menu: {total_harga}")
                            print(f"Uang dikasih: {uang}")
                            print(f"Kembalian: {kembalian}")
                            print("Status Transaksi: Berhasil")
                            return kembalian
                        
                    except ValueError:
                        print("Masukkan jumlah dengan benar")
                        continue
        print("Id tidak ada")
        return
