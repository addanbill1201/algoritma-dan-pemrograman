# Parameter NPM
x = 6
y = 2
z = 26

total_belanja = 0
jumlah_transaksi = 0

persen_diskon = 5 + x
batas_diskon = 50000 + z * 1000

# Menampilkan parameter
print("X =", x)
print("Y =", y)
print("Z =", z)
print("Persen diskon =", persen_diskon, "%")
print("Batas diskon = Rp", batas_diskon)

# Daftar menu
print("\n=== MENU KANTIN ===")
print("1. Nasi Goreng  - Rp12.000")
print("2. Mie Goreng   - Rp10.000")
print("3. Es Teh       - Rp3.000")
print("4. Es Jeruk     - Rp5.000")
print("0. Selesai")

while True:
    pilihan = int(input("\nPilih menu: "))

    if pilihan == 0:
        break

    elif pilihan == 1:
        harga = 12000
        menu = "Nasi Goreng"

    elif pilihan == 2:
        harga = 10000
        menu = "Mie Goreng"

    elif pilihan == 3:
        harga = 3000
        menu = "Es Teh"

    elif pilihan == 4:
        harga = 5000
        menu = "Es Jeruk"

    else:
        print("Pilihan tidak tersedia!")
        continue

    jumlah = int(input("Jumlah pembelian: "))

    if jumlah < 1:
        print("Jumlah harus minimal 1!")
        continue

    subtotal = harga * jumlah

    total_belanja += subtotal
    jumlah_transaksi += 1

    print("Menu:", menu)
    print("Subtotal: Rp", subtotal)

# Menghitung diskon
if total_belanja >= batas_diskon:
    diskon = total_belanja * persen_diskon // 100
else:
    diskon = 0

total_bayar = total_belanja - diskon

# Menampilkan nota
print("\n=== NOTA PEMBELIAN ===")
print("Jumlah transaksi:", jumlah_transaksi)
print("Total sebelum diskon: Rp", total_belanja)
print("Diskon: Rp", diskon)
print("Total bayar: Rp", total_bayar)
print("Program selesai.")