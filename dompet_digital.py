# Sistem Dompet Digital

# Data akun disimpan dalam dictionary
akun = {"admin": "1234"}

# Data profil tiap akun (nested dictionary)
profil = {
    "admin": {"nama": "Administrator", "alamat": "-", "hp": "0000", "saldo": 0, "transaksi": []}
}

# Menu utama (tuple)
menu = ("Register", "Login", "Keluar")

# Menu setelah login (tuple)
menu_login = ("Lihat Profil", "Top Up Saldo", "Transfer", "Riwayat Transaksi", "Update Profil", "Hapus Akun", "Logout")

# Fungsi register
def register():
    print("\n=== Register Akun Baru ===")
    while True:
        user = input("Masukkan ID: ")
        if user in akun:
            print("ID sudah terdaftar, coba lagi!")
        else:
            break
    password = input("Masukkan Password: ")
    akun[user] = password
    nama = input("Masukkan Nama: ")
    alamat = input("Masukkan Alamat: ")
    hp = input("Masukkan No HP: ")
    profil[user] = {"nama": nama, "alamat": alamat, "hp": hp, "saldo": 0, "transaksi": []}
    print("Akun berhasil dibuat!\n")

# Fungsi login
def login():
    print("\n=== Login ===")
    user = input("ID: ")
    pw = input("Password: ")
    if user in akun and akun[user] == pw:
        print(f"Selamat datang, {profil[user]['nama']}!\n")
        after_login(user)
    else:
        print("Login gagal! Cek ID/Password.\n")

# Fungsi setelah login
def after_login(user):
    while True:
        print("=== Menu Dompet Digital ===")
        for i, m in enumerate(menu_login, 1):
            print(f"{i}. {m}")
        try:
            pilih = int(input("Pilih menu: "))
            if pilih == 1:
                print("\n-- Profil Akun --")
                for k, v in profil[user].items():
                    if k != "transaksi":
                        print(f"{k.capitalize()}: {v}")
                print()
            elif pilih == 2:
                jumlah = int(input("Masukkan jumlah Top Up: "))
                profil[user]["saldo"] += jumlah
                profil[user]["transaksi"].append(("Top Up", jumlah))
                print("Top Up berhasil!\n")
            elif pilih == 3:
                tujuan = input("Masukkan ID tujuan: ")
                if tujuan in akun:
                    jumlah = int(input("Jumlah Transfer: "))
                    if profil[user]["saldo"] >= jumlah:
                        profil[user]["saldo"] -= jumlah
                        profil[tujuan]["saldo"] += jumlah
                        profil[user]["transaksi"].append((f"Transfer ke {tujuan}", -jumlah))
                        profil[tujuan]["transaksi"].append((f"Transfer dari {user}", jumlah))
                        print("Transfer berhasil!\n")
                    else:
                        print("Saldo tidak cukup!\n")
                else:
                    print("ID tujuan tidak ditemukan!\n")
            elif pilih == 4:
                print("\n-- Riwayat Transaksi --")
                for t in profil[user]["transaksi"]:
                    print(f"{t[0]}: {t[1]}")
                print()
            elif pilih == 5:
                print("\n-- Update Profil --")
                profil[user]["nama"] = input("Nama baru: ")
                profil[user]["alamat"] = input("Alamat baru: ")
                profil[user]["hp"] = input("No HP baru: ")
                print("Profil berhasil diupdate!\n")
            elif pilih == 6:
                konfirmasi = input("Yakin hapus akun? (y/n): ")
                if konfirmasi.lower() == 'y':
                    del akun[user]
                    del profil[user]
                    print("Akun berhasil dihapus!\n")
                    break
            elif pilih == 7:
                print("Logout berhasil!\n")
                break
            else:
                print("Pilihan tidak ada!\n")
        except ValueError:
            print("Input harus berupa angka!\n")

# Program utama
while True:
    print("=== Aplikasi Dompet Digital ===")
    for i, m in enumerate(menu, 1):
        print(f"{i}. {m}")
    try:
        pilih = int(input("Pilih menu: "))
        if pilih == 1:
            register()
        elif pilih == 2:
            login()
        elif pilih == 3:
            print("Terima kasih telah menggunakan Dompet Digital!")
            break
        else:
            print("Pilihan tidak tersedia!\n")
    except ValueError:
        print("Input harus berupa angka!\n")
