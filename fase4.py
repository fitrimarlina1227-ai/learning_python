def simpan_barang(nama, jumlah):
    with open("daftar_simpan.txt","a",encoding="utf-8") as file:
        file.write(f"{nama} - jumlah: {jumlah}\n")
def baca_barang():
    try:
        with open("daftar_simpan.txt","r",encoding="utf-8") as file:
            isi = file.read()
            if isi.strip():
                print(f"--- Isi File ---\n{isi}")
            else:
                print("File masih kosong")
    except FileNotFoundError:
        print("File belum tersedia")
nama_barang= input("Masukkan nama barang: ")
try:
    jumlah_barang = int(input("Masukkan jumlah barang: "))
    simpan_barang(nama_barang, jumlah_barang)
    baca_barang()
except ValueError:
    print("Jumlah harus berupa angka bulat!")