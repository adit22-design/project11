roti = {
    "R01": {"nama": "Roti Coklat", "harga": 8000, "stok": 10},
    "R02": {"nama": "Roti Keju", "harga": 9000, "stok": 7}
}

username = "aditganteng"
password = "200922"

def login():
    print("=== LOGIN TOKO ROTI ===")
    u = input("Username : ")
    p = input("Password : ")

    if u == username and p == password:
        print("Login berhasil\n")
        menu()
    else:
        print("Login gagal")


def lihat_roti():
    print("\nData Roti")
    for kode in roti:
        print("Kode :", kode)
        print("Nama :", roti[kode]["nama"])
        print("Harga :", roti[kode]["harga"])
        print("Stok :", roti[kode]["stok"])
        print("-----------------")


def tambah_roti():
    kode = input("Kode roti : ")
    nama = input("Nama roti : ")
    harga = int(input("Harga : "))
    stok = int(input("Stok : "))

    roti[kode] = {"nama": nama, "harga": harga, "stok": stok}

    print("Roti berhasil ditambah")


def ubah_roti():
    kode = input("Masukkan kode roti : ")

    if kode in roti:
        nama = input("Nama baru : ")
        harga = int(input("Harga baru : "))
        stok = int(input("Stok baru : "))

        roti[kode]["nama"] = nama
        roti[kode]["harga"] = harga
        roti[kode]["stok"] = stok

        print("Data berhasil diubah")
    else:
        print("Kode tidak ditemukan")


def hapus_roti():
    kode = input("Kode roti yang ingin dihapus : ")

    if kode in roti:
        del roti[kode]
        print("Data roti dihapus")
    else:
        print("Kode tidak ada")


def menu():
    while True:
        print("\n=== MENU TOKO ROTI ADIT ===")
        print("1. Lihat Data Roti")
        print("2. Tambah Roti")
        print("3. Ubah Data Roti")
        print("4. Hapus Roti")
        print("5. Keluar")

        pilih = input("Pilih menu : ")

        if pilih == "1":
            lihat_roti()
        elif pilih == "2":
            tambah_roti()
        elif pilih == "3":
            ubah_roti()
        elif pilih == "4":
            hapus_roti()
        elif pilih == "5":
            print("Program selesai")
            break
        else:
            print("Menu tidak ada")


login()