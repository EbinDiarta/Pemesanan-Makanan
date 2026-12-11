from abc import ABC, abstractmethod

class HitungHarga(ABC):
    def __init__(self, pesanan,menu):
        self.pesanan = pesanan
        self.menu = menu
    
    def ambil_pesanan(self):
        return self.pesanan.get_pesanan
    
    def ambil_menu(self):
        return self.menu.get_menu
    
    @abstractmethod
    def hitung_harga(self):
        pass