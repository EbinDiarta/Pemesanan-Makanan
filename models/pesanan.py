import random
from harga.hitungpesanan import HitungHargaPesanan
class Pesanan():
    def __init__(self, makanan,):
        self.makanan = makanan
        self.__pesanan =[]
        self.harga = HitungHargaPesanan(self, self.makanan)
        
    def ambil_menu(self):
        return self.makanan.get_menu
    
    @property
    def get_pesanan(self):
        return self.__pesanan
    
    def tambah_pesanan(self):
        while True:
            self.id_Pesanan = random.randint(1000,9999)
            if not any(p["Id_Pesanan"] == self.id_Pesanan for p in self.__pesanan):
                break
            
        daftar_menu = []
        self.status = "Belum"
        while True:
            while True:
                try:
                    no = int(input("Masukkan nomor menu: "))
                    
                    MENU = self.ambil_menu()
                    if 1 <= no <= len(MENU): 
                        menu_dipilih = MENU[no - 1]
                        nama = menu_dipilih["Nama_Menu"]
                        break
                    else:
                        print("Menu tidak ada")
                        continue
                        
                except ValueError:
                    print("Pilihan tidak boleh kosong")
                    continue
                
            while True:
                try:
                    jumlah = int(input("Jumlah pesanan: "))

                    if jumlah <= 0:
                        print("Jumlah harus lebih dari 0")
                        continue

                    if jumlah > menu_dipilih["Stok"]:
                        print("Jumlah melebihi stok")
                        continue

                    break

                except ValueError:
                    print("Jumlah harus berupa bilangan bulat")

            self.kategori = menu_dipilih["Kategori"]
            self.jumlah = jumlah
            
            menu_dipilih["Stok"] -= jumlah
                
            
            
            pesann = {
                "Menu": nama,
                "Kategori": self.kategori,
                "Jumlah": self.jumlah
                
                
            }
            
            daftar_menu.append(pesann)
            
            tambah = input("Tambah menu lagi? (y/n): ").lower()
            
            if tambah != "y":
                break
            
        daftar_pesanan = {
                        "Id_Pesanan": self.id_Pesanan,
                        "Daftar_Menu": daftar_menu,
                        "Status_Pembayaran": self.status
                    }
            
        self.__pesanan.append(daftar_pesanan)
        print("=" * 50 )
        print("Pesanan berhasil ditambahkan!")
        print(f"ID Pesanan: {self.id_Pesanan}")

    def hitung_harga(self, cari):
        total_harga = 0

        for i in self.__pesanan:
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

    def lihat_pesanan(self):
        try:
            detail = int(input("Masukkan ID Pesanan: "))
            print("-" * 50 )
        except ValueError:
            print("ID harus berupa angka")
            return

        for i in self.__pesanan:
            if detail == i["Id_Pesanan"]:

                print("-" * 35)
                print(f"ID Pesanan: {i['Id_Pesanan']}")
                print("-" * 35)

                for pesanan in i["Daftar_Menu"]:
                    for menu in self.ambil_menu():

                        if pesanan["Menu"] == menu["Nama_Menu"]:
                            print(f"Nama Menu         : {pesanan['Menu']}")
                            print(f"Kategori          : {pesanan['Kategori']}")
                            print(f"Jumlah Pesanan    : {pesanan['Jumlah']}")
                            print(f"Harga Satuan      : {menu['Harga']}")

                            subtotal = int(pesanan["Jumlah"]) * float(menu["Harga"])

                            print(f"Subtotal          : {subtotal}")
                            print("-" * 35)

                print(f"Total Harga       : {self.harga.hitung_harga(detail)}")
                print(f"Status Pembayaran : {i['Status_Pembayaran']}")
                print("-" * 35)
                return

        print("ID pesanan tidak ditemukan")
        
    def ganti_pesanan(self):
        while True:
            try:
                ganti = int(input("Masukkan ID Pesanan: "))
                print("-" * 50)
                break
            except ValueError:
                print("ID Pesanan harus berupa angka!")

        for i in self.__pesanan:
            if ganti == i["Id_Pesanan"]:

                for pesanan in i["Daftar_Menu"]:
                    print(f"\nMenu saat ini: {pesanan['Menu']}")

                    menu_lama = None

                    for m in self.ambil_menu():
                        if pesanan["Menu"] == m["Nama_Menu"]:
                            menu_lama = m
                            break

                    if menu_lama is None:
                        print("Menu lama tidak ditemukan!")
                        continue

                    while True:
                        try:
                            nama = int(input("Masukkan nomor menu baru: "))

                            daftar = self.ambil_menu()

                            if 1 <= nama <= len(daftar):
                                menu_dipilih = daftar[nama - 1]
                                break
                            else:
                                print("Menu tidak tersedia!")

                        except ValueError:
                            print("Nomor menu harus berupa angka!")

                    while True:
                        try:
                            jumlah = int(input("Masukkan jumlah pesanan: "))

                            if jumlah <= 0:
                                print("Jumlah harus lebih dari 0!")
                                continue

                            stok_tersedia = menu_dipilih["Stok"]

                            if menu_dipilih == menu_lama:
                                stok_tersedia += pesanan["Jumlah"]

                            if jumlah > stok_tersedia:
                                print("Stok tidak mencukupi!")
                                continue

                            menu_lama["Stok"] += pesanan["Jumlah"]

                            menu_dipilih["Stok"] -= jumlah

                            pesanan["Menu"] = menu_dipilih["Nama_Menu"]
                            pesanan["Kategori"] = menu_dipilih["Kategori"]
                            pesanan["Jumlah"] = jumlah
                            pesanan["Harga"] = menu_dipilih["Harga"]

                            break

                        except ValueError:
                            print("Jumlah harus berupa angka!")

                print("\nPesanan berhasil diganti!")
                return

        print("ID Pesanan tidak ditemukan!")
        
    def hapus_pesanan(self):
        try:
            hapus = int(input("Pilih id_menu yang dihapus: "))
            print("-" * 50 )
        except ValueError:
            print("Pilihan harus berupa angka")
            return
        for i in self.__pesanan:
            if hapus == i["Id_Pesanan"]:
                if i["Status_Pembayaran"] == "Lunas":
                    print("Pesanan sudah dibayar dan tidak dapat dihapus!")
                    return
            
                for nomor, menu in enumerate(i["Daftar_Menu"], 1):
                    print(f"{nomor}. {menu['Menu']} - {menu['Jumlah']}")

                try:
                    pilihan = int(input("Pilih nomor menu yang dihapus: "))
                except ValueError:
                    print("Pilihan harus berupa angka")
                    return
                
                if 1 <= pilihan <= len(i["Daftar_Menu"]):
                    pesanann = i["Daftar_Menu"][pilihan -1]
                    
                    for m in self.ambil_menu():
                        if m["Nama_Menu"] == pesanann["Menu"]:
                            m["Stok"] += int(pesanann["Jumlah"])
                            break
                    else:
                        print("Data menu tidak ada")
                        return
                    
                    i["Daftar_Menu"].pop(pilihan - 1)

                    if not i["Daftar_Menu"]:
                        self.__pesanan.remove(i)

                    print("Menu berhasil dihapus!")
                    return
                else:
                    print("Nomor menu tidak tersedia!")
                    return
        print("ID Pesanan tidak ditemukan!")
            
    def daftar_pesanan(self):
        print("Daftar Pesanan")
        for no, i in enumerate(self.__pesanan, 1):
            print(f" {no} - {i["Id_Pesanan"]}")
            

