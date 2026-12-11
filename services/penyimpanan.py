
import csv
from pathlib import Path

DATABASE = Path(__file__).resolve().parent.parent / "database"

FILE_MENU = DATABASE / "Menu.csv"
FILE_PESANAN = DATABASE / "Pesanan.csv"
FILE_USERS = DATABASE / "Users.csv"

class Penyimpanan():
    def __init__(self, menu, pesanan, login):
        self.menu = menu
        self.pesanan = pesanan
        self.login = login
        
    def simpan_menu(self):
            with open(FILE_MENU,"w", newline="") as file:
                fieldnames = ["Nama_Menu","Kategori", "Harga", "Stok"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.menu.get_menu)
            #print("Data berhasil disimpan")
            
    def load_menu(self):
        try:
            with open(FILE_MENU, "r", newline="") as file:
                reader = csv.DictReader(file)

                self.menu.get_menu.clear()

                for row in reader:
                    data = {
                        "Nama_Menu": row["Nama_Menu"],
                        "Kategori": row["Kategori"],
                        "Harga": float(row["Harga"]),
                        "Stok": int(row["Stok"])
                    }

                    self.menu.get_menu.append(data)

            #print("Data menu berhasil dimuat")

        except FileNotFoundError:
            with open(FILE_MENU, "w", newline="") as file:
                header = ["Nama_Menu", "Kategori", "Harga", "Stok"]
                writer = csv.DictWriter(file, fieldnames=header)
                writer.writeheader()

            #print("CSV berhasil dibuat")

    def load_pesanan(self):
        self.pesanan.get_pesanan.clear()
        try:
            with open(FILE_PESANAN, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader: 
                    id_pesanan = int(row["Id_Pesanan"])

                    for pesanan in self.pesanan.get_pesanan:
                        if pesanan["Id_Pesanan"] == id_pesanan:
                            pesanan["Daftar_Menu"].append({
                                "Menu": row["Menu"],
                                "Kategori": row["Kategori"],
                                "Jumlah": int(row["Jumlah"])
                            })
                            break

                    else:
                        self.pesanan.get_pesanan.append({
                            "Id_Pesanan": id_pesanan,
                            "Daftar_Menu": [{
                                "Menu": row["Menu"],
                                "Kategori": row["Kategori"],
                                "Jumlah": int(row["Jumlah"])
                            }],
                            "Status_Pembayaran": row["Status_Pembayaran"]
                        })
            #print("Data pesanan berhasil dimuat")

        except FileNotFoundError:
            print("File Pesanan.csv tidak ditemukan")
            
    def simpan_pesanan(self):
        with open(FILE_PESANAN,"w", newline="") as file:
            fieldnames = ["Id_Pesanan","Menu", "Kategori", "Jumlah", "Status_Pembayaran"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for pesanan in self.pesanan.get_pesanan:
                for menu in pesanan["Daftar_Menu"]:
                    data = {
                        "Id_Pesanan": pesanan["Id_Pesanan"],
                        "Menu": menu["Menu"],
                        "Kategori": menu["Kategori"],
                        "Jumlah": menu["Jumlah"],
                        "Status_Pembayaran": pesanan['Status_Pembayaran']
                    }
                    writer.writerow(data)
        #print("Data berhasil disimpan")
                
    def load_users(self):
        try:
            self.login.get_users.clear()

            with open(FILE_USERS, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for baris in reader:
                    self.login.get_users.append(baris)

        except FileNotFoundError:
            print("File Users.csv tidak ditemukan")
            
    def simpan_users(self):
        try:
            with open(FILE_USERS, "w", newline="") as file:
                fieldnames = ["username","password","role"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(self.login.get_users)
        except FileNotFoundError:
            print("File Users.csv tidak ditemukan")