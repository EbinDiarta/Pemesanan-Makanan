import time
import os
from services.penyimpanan import Penyimpanan
import hashlib
import hmac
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
    
    def hash_password(self, password):
        salt = os.urandom(16)

        hashed = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt,
            600000
        )

        return salt.hex() + ":" + hashed.hex()
    
    def verifikasi_password(self, password, password_hash):
        salt, hash_asli = password_hash.split(":", 1)

        salt = bytes.fromhex(salt)

        hash_baru = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt,
            600000
        )

        return hmac.compare_digest(
            hash_baru.hex(),
            hash_asli
        )
    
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
        self.objek_apk.objek_penyimpanan.load_users()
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
                    
                    if self.verifikasi_password(password, i['password']):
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
        self.objek_apk.objek_penyimpanan.load_users()
        os.system('cls' if os.name == 'nt' else 'clear') 
        print("\n" + "=" * 40)
        print("             PENDAFTARAN AKUN")
        print("=" * 40)

        nama = input("  Username : ")
        pw = input("  Password : ")

        print("-" * 40)
        print("  Akun berhasil didaftarkan!")
        print("=" * 40)

        password_hash = self.hash_password(pw)
        user = {
            'username': nama,
            'password': password_hash,
            'role': 'pelanggan'
        }
        
        self.__users.append(user)
        self.objek_apk.objek_penyimpanan.simpan_users()
        self.cek_login()
