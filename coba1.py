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
        continue
    
    luas = hitung_luas(panjang, lebar)

    riwayat_luas.append(luas)
    print(f"Jadi luasnya adalah {luas}")

    cek_kategori(panjang, lebar, luas)

    kata = input("Apakah kamu mau melanjutkan berhitung? (ya/tidak)")
    if kata.lower() == "tidak":
        print("Terima kasih, berikut adalah riwayat luas yang sudah kamu hitung!")
        for hasil in riwayat_luas:
            print(f"- {hasil}")
        break