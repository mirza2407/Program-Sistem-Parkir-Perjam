1# Program Sistem Parkir Per Jam

# Input
jam_masuk = int(input("Masukkan jam masuk kendaraan (0-23): "))
jam_keluar = int(input("Masukkan jam keluar kendaraan (0-23): "))

jenis = (input("Masukkan jenis kendaraan (motor/mobil)" ))

# Processing & Decision
lama_parkir = jam_keluar - jam_masuk
if jenis == "mobil":
    tarif_awal = 5000
    tarif_tambahan = 3000
elif jenis == "motor":
    tarif_awal = 3000
    tarif_tambahan = 2000
else:     
    print("Jenis kendaraan tidak dikenali.")
    exit()

if lama_parkir <= 0:
    print("Data salah! Jam keluar harus lebih besar dari jam masuk.")
else:
    total_bayar = lama_parkir * tarif_tambahan + tarif_awal
    # Output
    print("Lama parkir:", lama_parkir, "jam")
    print("Total biaya parkir: Rp", total_bayar)
