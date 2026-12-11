#Mulai belajar python hari ini
nama_produk = input("Apa nama produk: ")
harga_satuan = int(input("Berapa harga satuannya: "))
print(f"Harga satuan {nama_produk} adalah Rp{harga_satuan}")

jumlah_beli = int(input("Berapa jumlah belinya: "))

total_bayar = harga_satuan * jumlah_beli
print(f"jadi total bayarnya adalah Rp{total_bayar}")
menit = int(input("Masukkan menitnya: "))
jam = menit // 60
sisa_menit = menit % 60

print(f"{menit} menit sama dengan {jam} jam {sisa_menit} menit.")