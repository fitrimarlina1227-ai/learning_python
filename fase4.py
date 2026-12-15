def simpan_barang(nama, jumlah):
    with open("daftar_simpan.txt","a",encoding="utf-8") as file:
        file.write(f"{nama} - jumlah = {jumlah}\n")
def baca_barang():
    try:
        with open("daftar_simpan.txt","r",encoding="utf-8") as file:
            baris_list = file.readlines()
        if baris_list:
            print(f"--- Daftar Barang Tersimpan ---")
            for baris in baris_list:
                print(f"{baris.strip()}")
        else:
            print("File masih kosong")
    except FileNotFoundError:
        print("File belum tersedia")
while True:
    print("1. Tambah barang\n2. Lihat daftar barang\n3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ").strip()
    if pilihan == "1":
        nama_barang = input("Masukkan nama barang: ")
        try:
            jumlah_barang = int(input("Masukkan jumlah barang: "))
            simpan_barang(nama_barang, jumlah_barang)
        except ValueError:
            print("Jumlah yang dimasukkan harus angka bulat")
    elif pilihan == "2":
        baca_barang()
    elif pilihan == "3":
        print("Program selesai. Terima kasih !")
        break
    else:
        print("Pilihan tidak valid.")