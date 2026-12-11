isi_data = int(input("Masukkan jumlah data keuntungan:"))

keuntungan = []
jumlah = 0
total = 0

if isi_data <= 0:
    print("Jumlah data harus lebih dari 0")
else:
    for i in range(isi_data):
        angka = int(input("Masukkan keuntungan: "))
        keuntungan.append(angka)

    terbesar = keuntungan[0]
    terkecil = keuntungan[0]

    for angka in keuntungan:
        jumlah = jumlah + 1
        total = total + angka

        if angka > terbesar:
            terbesar = angka

        if angka < terkecil:
            terkecil = angka

    rata_rata = total / jumlah

    print("Total keuntungan =", total)
    print("Jumlah data =", jumlah)
    print("Rata-rata keuntungan =", rata_rata)
    print("Keuntungan terbesar =", terbesar)
    print("Keuntungan terkecil =", terkecil)