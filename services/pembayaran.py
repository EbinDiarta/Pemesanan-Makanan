from abc import ABC, abstractmethod


class Pembayaran(ABC):
    def __init__(self, pesanan,menu):
        self.pesanan = pesanan
        self.menu = menu
    
    def ambil_pesanan(self):
        return self.pesanan.get_pesanan
    
    def ambil_menu(self):
        return self.menu.get_menu

    @abstractmethod
    def bayar(self):
        pass
        
    def transaksi_berhasil(self, id):
        for i in self.ambil_pesanan():
            if id == i["Id_Pesanan"]:
                i["Status_Pembayaran"] = "Lunas"
                return
        print("Pesanan tidak ada")
        
      