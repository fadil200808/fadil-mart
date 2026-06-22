

tanya_transaksi = "y"
while tanya_transaksi == "y":
    print("==============================")
    print("          Fadil Mart          ")
    print("==============================")

    jumlah_air = int(input("jumlah air: "))
    jumlah_roti = int(input("jumlah roti: "))
    jumlah_susu = int(input("jumlah susu: "))
    uang_bayar = int(input("jumlah uang: "))

    harga_air = 3000
    harga_roti = 5000
    harga_susu = 7000

    total_air = harga_air * jumlah_air
    total_roti = harga_roti * jumlah_roti
    total_susu = harga_susu * jumlah_susu

    total_harga = total_roti + total_air + total_susu
    kembalian = uang_bayar - total_harga

    if uang_bayar < total_harga:
        print("uang anda tidak cukup!")
    else:
        print(f"harga air: Rp{total_air:,}".replace(",", "."))
        print(f"harga roti: Rp{total_roti:,}".replace(",", "."))
        print(f"harga susu: Rp{total_susu:,}".replace(",", "."))
        print(f"total harga: Rp{total_harga:,}".replace(",", "."))
        print(f"kembalian: Rp{kembalian:,}".replace(",", "."))

        tanya_transaksi = input("transaksi lagi? (y/n): ")

print("terimakasih sudah belanja di fadil mart!")