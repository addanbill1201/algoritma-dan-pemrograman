# Parameter NPM 26
x = 6
angka = 1
jumlah_tampil = 0

angka_lewati = x + 1
angka_berhenti = x + 10

# Menampilkan parameter
print("X =", x)
print("Angka lewati =", angka_lewati)
print("Angka berhenti =", angka_berhenti)

print("\nHasil perulangan:")

while True:
    if angka == angka_berhenti:
        break

    if angka == angka_lewati:
        angka += 1
        continue

    print(angka)
    jumlah_tampil += 1
    angka += 1

print("\nJumlah angka ditampilkan =", jumlah_tampil)
print("Program selesai.")