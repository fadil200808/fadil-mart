
def hitung_total(jumlah, harga):
    return jumlah * harga

def hitung_total_belanjaan(total_a, total_b, total_c):
    return total_a + total_b + total_c

def hitung_kembalian(uang, total_belanjaan):
    return uang - total_belanjaan

riwayat_transaksi = []

while True:
    print("====================")
    print("    FADIL MART    ")
    print("====================")
    print("1. Mulai Transkasi")
    print("2. Lihat Riwayat")
    print("3. Keluar")

    pilihan = int(input("pilih nomor 1/2/3: "))

    if pilihan == 1:
        harga_produk = {
            "roti": 4000,
            "air": 3000,
            "susu": 7000
        }

        jumlah_roti = int(input("Masukkan jumlah roti: "))
        jumlah_air = int(input("Masukkan jumlah air: "))
        jumlah_susu = int(input("Masukkan jumlah susu: "))
        uang = int(input("Masukkan jumlah uang: "))

        total_roti = hitung_total(jumlah_roti, harga_produk["roti"])
        total_susu = hitung_total(jumlah_susu, harga_produk["susu"])
        total_air = hitung_total(jumlah_air, harga_produk["air"])
        total_belanjaan = hitung_total_belanjaan(total_susu, total_roti, total_air)
        kembalian_uang = hitung_kembalian(uang, total_belanjaan)

        if uang < total_belanjaan:
            print("Uang anda tidak cukup!")
            print(f"uang anda: Rp{uang:,}".replace(",", "."))
            print(f"susu: {jumlah_susu}x = Rp{total_susu:,}".replace(",", "."))
            print(f"roti: {jumlah_roti}x = Rp{total_roti:,}".replace(",", "."))
            print(f"tambah Rp{total_susu + total_roti + total_air - uang:,} agar mencukupi..".replace(",", "."))
        else:
            print(f"uang anda: Rp{uang:,}".replace(",", "."))
            print(f"susu: {jumlah_susu}x = Rp{total_susu:,}".replace(",", "."))
            print(f"roti: {jumlah_roti}x = Rp{total_roti:,}".replace(",", "."))
            print(f"air: {jumlah_air}x = Rp{total_air:,}".replace(",", "."))
            print(f"Total belanjaan: Rp{total_belanjaan:,}".replace(",", "."))
            print(f"kembalian: Rp{kembalian_uang:,}".replace(",", "."))

        transaksi_baru = {
            "barang": "roti, air, susu",
            "jumlah": jumlah_roti + jumlah_air + jumlah_susu,
            "total": total_belanjaan
        }
        riwayat_transaksi.append(transaksi_baru)

    elif pilihan == 2:
        for i, transaksi in enumerate(riwayat_transaksi):
            print(f"Transaksi {i+1}: {transaksi['barang']} - Rp{transaksi['total']:,}".replace(",","."))

    elif pilihan == 3:
        print("Terima kasih...")
        break

    else:
        print("Pilihan tidak valid!")


