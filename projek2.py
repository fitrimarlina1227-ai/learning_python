#keputusan sederhana (if dan else)
stok_barang = int(input("Berapa stok barangnya: "))
if stok_barang > 0:
    print("Barang tersedia")
else:
    print("Stok habis")

#3 kondisi
total_belanja = int(input("Masukkan total belanjanya: "))
if total_belanja >= 100000:
    print("Dapat diskon 10%")
elif total_belanja >= 50000:
    print("Dapat diskon 5%")
else:
    print("Belum dapat diskon")

#perulangan for dan range()
batas = int(input("Masukkan batasnya: "))
for i in range(1, batas + 1):
    print(f"Angka ke-{i}")

#list
daftar_barang= ["kulkas", "lemari", "meja"]
daftar_barang.append("kursi")
for item in daftar_barang:
    print(f"Daftar barang {item}")