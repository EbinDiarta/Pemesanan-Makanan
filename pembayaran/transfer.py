from services.pembayaran import Pembayaran
class Transfer(Pembayaran):
    def bayar(self):
        try:
            id = int(input("Masukkan ID Pesanan: "))
            print("-" * 50 )
        except ValueError:
            print("ID Pesanan harus berupa angka")
            return
        for i in self.ambil_pesanan():
            if id == i["Id_Pesanan"]:
                if i["Status_Pembayaran"] == "Lunas":
                    print("Pesanan sudah di bayar")
                    return
                
                harga = self.pesanan.hitung_harga(id)
                pajak = 2
                
                total_harga = harga + (pajak/100) * harga
                
                print(f"Harga Pesanan: {harga}")
                print(f"Biaya Administrasi: {pajak}%")
                print(f"Total Pembayaran: {total_harga}")
                
                while True:
                    try:
                        uang = float(input("Masukkan nominal uang: "))
                        if uang < total_harga:
                            print("Uang tidak cukup")
                            continue
                        if uang > total_harga:
                            print("Uang anda melebihi")
                            continue
                        if uang == total_harga:
                            self.transaksi_berhasil(id)
                            print("Status Transaksi: Berhasil")
                            return
                        
                    except ValueError:
                        print("Masukkan jumlah dengan benar")
                        continue
        print("Id tidak ada")
        return

