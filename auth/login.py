import time
import os
from services.penyimpanan import Penyimpanan
class Login():
    def __init__(self, aplikasi):
        self.__users = []
        self.aplikasi = aplikasi

    @property
    def objek_apk(self):
        return self.aplikasi

    @property
    def get_users(self):
        return self.__users
    
    def cek_akun(self):
        print("=" * 50)
        print("             B L A Z Z   R E S T O")
        print("                 LOGIN SYSTEM")
        print("=" * 50)

        print()
        print("  [1] Login")
        print("  [2] Daftar Akun")
        print("  [0] Keluar")

        print("-" * 50)

        pil = input("  Masukkan pilihan: ")

        if pil == "1":
            self.cek_login()

        elif pil == "2":
            self.daftar_akun()

        elif pil == "0":
            print("Terima kasih telah menggunakan Blazz Resto.")
            return

        else:
            print("Pilihan tidak valid!")
    
    
    def cek_login(self):
        os.system('cls' if os.name == 'nt' else 'clear')  
        while True:
            print("=" * 50)
            print("              B L A Z Z   R E S T O")
            print("                  LOGIN SYSTEM")
            print("=" * 50)

            print("\nSilakan masukkan akun Anda untuk melanjutkan.\n")
                            
            while True:
                username = input("  Username  : ")
                if not username:
                    print("Username tidak boleh kosong")
                    continue
                break
            
            while True:
                    
                password = input("  Password  : ")
                if not password:
                    print("Password tidak boleh kosong")
                    continue
                break
            
            print("\n" + "-" * 50)
            print("  Memverifikasi akun...")
            print("-" * 50)
            time.sleep(3)
            data_akun = False
            for i in self.get_users:
                if username == i['username']:
                    data_akun = True
                    
                    if password == i['password']:
                        if i['role'] == 'admin':  
                            os.system('cls' if os.name == 'nt' else 'clear')  
                            self.objek_apk.admin()
                            
                        elif i['role'] == 'pelanggan':
                            os.system('cls' if os.name == 'nt' else 'clear') 
                            self.objek_apk.pengunjung()
                    
                    else:
                        print('Password salah')        
                    return
                
            if not data_akun:
                print("Username salah")
                
    
    def daftar_akun(self):
        os.system('cls' if os.name == 'nt' else 'clear') 
        print("\n" + "=" * 40)
        print("             PENDAFTARAN AKUN")
        print("=" * 40)

        nama = input("  Username : ")
        pw = input("  Password : ")

        print("-" * 40)
        print("  Akun berhasil didaftarkan!")
        print("=" * 40)

        user = {
            'username': nama,
            'password': pw,
            'role': 'pelanggan'
        }
        
        self.__users.append(user)
        self.objek_apk.objek_penyimpanan.simpan_users()
        self.cek_login()
