def hitung_luas(panjang, lebar):
    luas = panjang * lebar
    return luas

def cek_kategori(panjang, lebar, luas):
    if panjang == lebar:
        print("Ini adalah bangun persegi")
    elif luas > 100:
        print("Wah luas bidangnya cukup besar ya")
    else:
        print("Luas bidang standar")

riwayat_luas = []

while True:
    try:
        panjang = float(input("Masukkan panjangnya: "))
        lebar = float(input("Masukkan lebarnya: "))
    except ValueError:
        print("\nInput tidak valid, harap masukkan angka saja.\n")
        
    
    luas = hitung_luas(panjang, lebar)

    riwayat_luas.append(luas)
    print(f"Jadi luasnya adalah {luas}")

    cek_kategori(panjang, lebar, luas)
