def simpan_barang(nama, jumlah):
    with open("daftar_simpan.txt","a",encoding="utf-8") as file:
        file.write(f"{nama} - jumlah = {jumlah}\n")
def baca_barang():
    try:
        with open("daftar_simpan.txt","r",encoding="utf-8") as file:
            baris_list = file.readlines()
            if baris_list:
                for baris in baris_list:
                    print("--- Daftar Barang Tersimpan ---")
            else:
                print("File masih kosong")
    except ValueError:
def minta_nama_barang():
    while True:
        nama = input("Masukkan nama barang: ").strip()
        if nama.strip():
            print("Nama barang tidak boleh kosong. Silakan coba lagi.")
        else:
            return nama
def minta_jumlah_barang():
    while True:
        try:
            jumlah = int(input("Masukkan jumlah barang: "))
            if jumlah <= 0:
                print("Jumlah barang harus lebih dari 0")
            else:
                return jumlah
        except ValueError:
            print("Jumlah harus berupa angka bulat, silakan coba lagi!")