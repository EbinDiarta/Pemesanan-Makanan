class Menu():
    def __init__(self):
        self.__DaftarMenu = []
        
    def tambah_menu(self):
        while True:
            try:
                self.nama = input("Masukan nama menu: ").strip().title()
                if not self.nama:
                    raise ValueError ("Nama menu tidak boleh kosong")
                else:
                    break
            except ValueError as e:
                print(e)
                continue
        while True:
            try:
                self.kategori = input("Masukkan Kategori menu: ").strip().title()
                if self.kategori not in ["Makanan", "Minuman"]:
                    raise ValueError ("Nama Kategori harus makanan dan minuman")
                else:
                    break
            except ValueError as e:
                print(e)
                continue
            
        while True:
            try:
                self.harga = float(input("Masukkan harga: "))
                if self.harga < 0:
                    print("Harga tidak boleh negatif")
                    continue
                break
            except ValueError:
                print("tidak boleh kosong")
        while True:
            try:
                self.stok = int(input("Masukkan jumlah stok: "))

                if self.stok < 0:
                    print("Stok tidak boleh negatif")
                    continue

                break

            except ValueError:
                print("Stok harus berupa angka")
                continue
        
        menu = {
            "Nama_Menu": self.nama,
            "Kategori": self.kategori,
            "Harga": self.harga,
            "Stok": self.stok
        }
        
        self.__DaftarMenu.append(menu)
        print("-" * 25)
        print("Berhasil")
        print("-" * 25)
        
        
    def lihat_menu(self):
        if len(self.__DaftarMenu) == 0:
            print("\n" + "=" * 55)
            print("              DAFTAR MENU")
            print("=" * 55)
            print("              Menu belum tersedia.")
            print("=" * 55)
            return

        print("\n" + "=" * 55)
        print("                   BLAZZ RESTO")
        print("                   DAFTAR MENU")
        print("=" * 55)

        print(f"| {'No.':^5} | {'Nama Menu':^25} | {'Harga':^15} |")
        print("-" * 55)

        for nomor, i in enumerate(self.__DaftarMenu, start=1):
            print(
                f"| {nomor:^5} | "
                f"{i['Nama_Menu']:<25} | "
                f"{i['Harga']:>15,.0f} |"
            )

        print("=" * 55)
        print(f"Total Menu: {len(self.__DaftarMenu)}")
        print("=" * 55)

    
    def detail_menu(self):
        cari = int(input("Masukkan nomor menu: "))
        print("-" * 50 )
        data = self.get_menu
        
        if 1 <= cari <= len(data):
                print(f"Nama Menu: {data[cari - 1 ]["Nama_Menu"]}")
                print(f"Harga: {data[cari - 1 ]["Harga"]}")
                print(f"Kategori: {data[cari - 1 ]["Kategori"]}")
                print(f"Jumlah Stok: {data[cari - 1 ]["Stok"]}")
                
                return
            
        print("Menu tidak ada")
        return
    
    def ubah_menu(self):
        search = input("Masukkan menu yang mau diganti: ").strip().title()
        print("-" * 50 )
        for i in self.__DaftarMenu:
            if search == i["Nama_Menu"]:
                while True:
                    try:
                        i["Nama_Menu"] = input("Masukan nama menu: ").strip().title()
                        if not i["Nama_Menu"]:
                            raise ValueError ("Nama menu tidak boleh kosong")
                        else:
                            break
                    except ValueError as e:
                        print(e)
                        continue
                while True:
                    try:
                        kategori = input("Masukkan kategori: ").strip().title()

                        if kategori not in ["Makanan", "Minuman"]:
                            print("Kategori tidak valid")
                            continue

                        i["Kategori"] = kategori
                        break
                    except ValueError as e:
                        print(e)
                        continue
                
                while True:
                    try:
                        harga_baru = float(input("Masukkan harga baru: "))
                        if harga_baru < 0:
                            print("Harga tidak boleh negatif")
                            continue
                        i["Harga"] = harga_baru
                        break
                    
                    except ValueError:
                        print("tidak boleh kosong")
                        continue
                
                while True:
                    try:
                        stok_baru = int(input("Masukkan stok baru: "))

                        if stok_baru < 0:
                            print("Stok tidak boleh negatif")
                            continue

                        i["Stok"] = stok_baru
                        break

                    except ValueError:
                        print("Stok harus berupa angka")
                        
        else:
            print("menu tidak ada")
            
                        
    def hapus_menu(self):
        hapus = input("Masukkan menu yang mau dihapus: ").strip().title()
        print("-" * 50 )

        for i in self.__DaftarMenu:
            if hapus == i["Nama_Menu"]:
                self.__DaftarMenu.remove(i)
                print("Berhasil Dihapus")
                return

        print("Menu tidak ditemukan")

    @property
    def get_menu(self):
        return self.__DaftarMenu
    