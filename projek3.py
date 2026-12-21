#membuat fungsi
def cek_stok(jumlah):
    if jumlah > 0:
        print("Stok aman")
    else:
        print("Stok kosong")
cek_stok(10)

#materi singkat: return
def hitung_subtotal(harga, jumlah):
    subtotal = harga * jumlah
    return subtotal
total = hitung_subtotal(50000, 4)
print(f"Jadi totalnya adalah {total}")

#try dan except
try:
    jumlah_beli = input("Masukkan jumlah beli: ")
    print(f"Jumlah beli valid: {jumlah_beli}")
except ValueError:
    print("Masukkan angka yang valid")

