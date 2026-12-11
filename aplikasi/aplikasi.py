from models.menu import Menu
from models.pesanan import Pesanan
from pembayaran.tunai import Tunai
from pembayaran.transfer import Transfer
from services.penyimpanan import Penyimpanan
from auth import Login
from harga.hitungpesanan import HitungHargaPesanan

class Aplikasi:
    def __init__(self):
        self.__login = Login(self)
        self.menu = Menu()
        self.pesanan = Pesanan(self.menu)

        self.__penyimpanan = Penyimpanan(
            self.menu,
            self.pesanan,
            self.__login
        )

        self.__tunai = Tunai(
            self.pesanan,
            self.menu
        )

        self.__transfer = Transfer(
            self.pesanan,
            self.menu
        )

    @property
    def objek_login(self):
        return self.__login
    
    @property
    def objek_menu(self):
        return self.menu
    
    @property
    def objek_pesanan(self):
        return self.pesanan
    
    @property
    def objek_penyimpanan(self):
        return self.__penyimpanan 
    
    @property
    def objek_tunai(self):
        return self.__tunai
    
    @property
    def objek_transfer(self):
        return self.__transfer
    
    def main(self):
        print("       Food and Baverages        ")
        print("Delicious Food, Refreshing Drinks")
        print("  Selamat Datang Di Blazz Resto  ")
        while True:
            self.objek_penyimpanan.load_menu()
            print("=" * 50 )
            print(" 1. Login Admin")
            print(" 2. Pelanggan")
            print(" 0. Keluar")
            print("-" * 50 )
            pilihan = input("Pilih akses anda (0/1/2): ")
            print("-" * 50 )
            
            if pilihan == "1":
                pw = input("Masukkan Pasword: ").strip().lower()
                if pw == "admin123":
                    print("Welcome Admin")
                    while True:
                        print("=" * 50 )
                        print("1.Tambah Menu")
                        print("2.Edit Menu")
                        print("3.Hapus Menu")
                        print("4.Lihat Menu")
                        print("0.Logout")
                        print("=" * 50 )
                        pillih = input("Masukkan pilihan: ")
                        print("-" * 50 )
                        if pillih == "1":
                            self.objek_penyimpanan.load_menu()
                            self.objek_menu.tambah_menu()
                            self.objek_penyimpanan.simpan_menu()
                            
                        elif pillih == "2":
                            self.objek_penyimpanan.load_menu()
                            self.objek_menu.ubah_menu()
                            self.objek_penyimpanan.simpan_menu()
                            
                        elif pillih == "3":
                            self.objek_penyimpanan.load_menu()
                            self.objek_menu.hapus_menu()
                            self.objek_penyimpanan.simpan_menu()
                            
                        elif pillih == "4":
                            self.objek_menu.lihat_menu()
                            
                        elif pillih == "0":
                            print("Terima Kasih")
                            break
                        else:
                            print("Pilihan yang dimasukkan tidak ada")
                else:
                    print("Password anda salah")
                    
                    
            elif pilihan == "2":
                print("=" * 50 )
                self.objek_menu.lihat_menu()
                print("=" * 50 )
                while True:
                    self.objek_penyimpanan.load_menu()
                    print("=" * 50 )
                    print("1.Lihat Detail Menu")
                    print("2.Tambah Pesanan")
                    print("3.Edit Pesanan")
                    print("4.Hapus Pesanan")
                    print("5.Detail Pesanan")
                    print("6.Bayar")
                    print("7.Daftar Pemesanan")
                    print("0.Keluar")
                    
                    print("-" * 50 )
                    pilih = input ("Masukan Pilihan: ")
                    print("-" * 50 )
                    
                    if pilih == "1":
                        self.objek_menu.detail_menu()
                    elif pilih == "2":
                        self.objek_penyimpanan.load_pesanan()
                        self.objek_pesanan.tambah_pesanan()
                        self.objek_penyimpanan.simpan_pesanan()
                        self.objek_penyimpanan.simpan_menu()
                    elif pilih == "3":
                        self.objek_penyimpanan.load_pesanan()
                        self.objek_pesanan.ganti_pesanan()
                        self.objek_penyimpanan.simpan_pesanan()
                        self.objek_penyimpanan.simpan_menu()
                    elif pilih == "4":
                        self.objek_penyimpanan.load_pesanan()
                        self.objek_pesanan.hapus_pesanan()
                        self.objek_penyimpanan.simpan_pesanan()
                        self.objek_penyimpanan.simpan_menu()
                    elif pilih == "5":
                        self.objek_pesanan.lihat_pesanan()
                    elif pilih == "6":
                        while True:
                            print("=" * 50 )
                            print("1.Tunai")
                            print("2.Transfer")
                            print("0.Keluar")
                            print("-" * 50)
                            byr = input("Pilih Metode Pembayaran: ")
                            print("-" * 50)
                            if byr == "1":
                                self.objek_tunai.bayar()
                                self.objek_penyimpanan.simpan_pesanan()
                            elif byr == "2":
                                self.objek_transfer.bayar()
                                self.objek_penyimpanan.simpan_pesanan()
                            elif byr == "0":
                                break
                            else:
                                print("Pilihan salah")
                    elif pilih == "7":
                        self.objek_penyimpanan.load_pesanan()
                        self.objek_pesanan.daftar_pesanan()
                    elif pilih == "0":
                        print("Terima Kasih")
                        break
                    else:
                        print("Pilihan tidak ada")
                        
            elif pilihan == "0":
                print("Terima Kasih")
                break
            else:
                print("Pilihan Salah")

    def login(self):
        self.objek_penyimpanan.load_users()
        self.objek_login.cek_akun()
        
    def admin(self):
        
        print()
        print("=" * 50)
        print("                  BLAZZ RESTO")
        print("           Food and Beverages Restaurant")
        print("=" * 50)

        print("\n             ADMIN DASHBOARD")
        print("          Selamat Datang, Admin!\n")

        while True:
            print("+" + "-" * 48 + "+")
            print("|" + " " * 17 + "KELOLA MENU" + " " * 20 + "|")
            print("+" + "-" * 48 + "+")
            print("|   [1]  Tambah Menu                             |")
            print("|   [2]  Edit Menu                               |")
            print("|   [3]  Hapus Menu                              |")
            print("|   [4]  Lihat Menu                              |")
            print("|   [0]  Logout                                  |")
            print("+" + "-" * 48 + "+")

            pillih = input("\n  Masukkan pilihan Anda: ")

            print("\n" + "-" * 50)

            if pillih == "1":
                self.objek_penyimpanan.load_menu()
                self.objek_menu.tambah_menu()
                self.objek_penyimpanan.simpan_menu()
                
            elif pillih == "2":
                self.objek_penyimpanan.load_menu()
                self.objek_menu.ubah_menu()
                self.objek_penyimpanan.simpan_menu()
                
            elif pillih == "3":
                self.objek_penyimpanan.load_menu()
                self.objek_menu.hapus_menu()
                self.objek_penyimpanan.simpan_menu()
                
            elif pillih == "4":
                self.objek_penyimpanan.load_menu()
                self.objek_menu.lihat_menu()
                self.objek_penyimpanan.simpan_menu()
                
            elif pillih == "0":
                print("Terima Kasih")
                break
            else:
                print("Pilihan yang dimasukkan tidak ada")
                
    def pengunjung(self):
        
        print()
        print("=" * 50)
        print("                  BLAZZ RESTO")
        print("           Food and Beverages Restaurant")
        print("        Delicious Food, Refreshing Drinks")
        print("=" * 50)

        print("\n          SELAMAT DATANG DI BLAZZ RESTO!")
        print("              Silakan pilih menu Anda.\n")

        self.objek_penyimpanan.load_menu()
        self.objek_penyimpanan.load_pesanan()

        print("+" + "-" * 48 + "+")
        print("|" + " " * 17 + "DAFTAR MENU" + " " * 20 + "|")
        print("+" + "-" * 48 + "+")
        self.objek_menu.lihat_menu()
        print("+" + "-" * 48 + "+")

        while True:
            self.objek_penyimpanan.load_menu()

            print("\n+" + "-" * 48 + "+")
            print("|" + " " * 14 + "CUSTOMER DASHBOARD" + " " * 16 + "|")
            print("+" + "-" * 48 + "+")
            print("|   [1]  Lihat Detail Menu                       |")
            print("|   [2]  Tambah Pesanan                          |")
            print("|   [3]  Edit Pesanan                            |")
            print("|   [4]  Hapus Pesanan                           |")
            print("|   [5]  Detail Pesanan                          |")
            print("|   [6]  Bayar                                   |")
            print("|   [7]  Daftar Pemesanan                        |")
            print("|   [0]  Keluar                                  |")
            print("+" + "-" * 48 + "+")

            pilih = input("\n  Masukkan pilihan Anda: ")

            print("\n" + "-" * 50)
            
            if pilih == "1":
                self.objek_menu.detail_menu()
            elif pilih == "2":
                self.objek_penyimpanan.load_pesanan()
                self.objek_pesanan.tambah_pesanan()
                self.objek_penyimpanan.simpan_pesanan()
                self.objek_penyimpanan.simpan_menu()
            elif pilih == "3":
                self.objek_penyimpanan.load_pesanan()
                self.objek_pesanan.ganti_pesanan()
                self.objek_penyimpanan.simpan_pesanan()
                self.objek_penyimpanan.simpan_menu()
            elif pilih == "4":
                self.objek_penyimpanan.load_pesanan()
                self.objek_pesanan.hapus_pesanan()
                self.objek_penyimpanan.simpan_pesanan()
                self.objek_penyimpanan.simpan_menu()
            elif pilih == "5":
                self.objek_pesanan.lihat_pesanan()
            elif pilih == "6":
                while True:
                    print("=" * 50 )
                    print("1.Tunai")
                    print("2.Transfer")
                    print("0.Keluar")
                    print("-" * 50)
                    byr = input("Pilih Metode Pembayaran: ")
                    print("-" * 50)
                    if byr == "1":
                        self.objek_tunai.bayar()
                        self.objek_penyimpanan.simpan_pesanan()
                    elif byr == "2":
                        self.objek_transfer.bayar()
                        self.objek_penyimpanan.simpan_pesanan()
                    elif byr == "0":
                        break
                    else:
                        print("Pilihan salah")
            elif pilih == "7":
                self.objek_penyimpanan.load_pesanan()
                self.objek_pesanan.daftar_pesanan()
            elif pilih == "0":
                print("Terima Kasih")
                break
            else:
                print("Pilihan tidak ada")
