from services.hitung_harga import HitungHarga
class HitungHargaPesanan(HitungHarga):
    def hitung_harga(self, cari):
        total_harga = 0
        for i in self.ambil_pesanan():
            if cari == i["Id_Pesanan"]:
                for pesanan in i["Daftar_Menu"]:
                    for menu in self.ambil_menu():

                        if pesanan["Menu"] == menu["Nama_Menu"]:
                            jumlah = int(pesanan["Jumlah"])
                            harga = float(menu["Harga"])

                            subtotal = jumlah * harga
                            total_harga += subtotal

                return total_harga

        print("ID tersebut tidak ada pesanan")
        return 0
