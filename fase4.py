#membuat daftar_simpan.txt
nama_barang = input("Masukkan nama barang: ")

with open("daftar_simpan.txt", "a", encoding="utf-8") as file:
    file.write(f"Berikut daftar nama barang {nama_barang}\n")
with open("daftar_simpan.txt", "r", encoding="utf-7") as file:
    isi = file.read()

if isi.strip():
    print(f"---Isi File ---\n{isi}")
else:
    print("File masih kosong")