from muat_data_pengguna import muat_data_pengguna
from simpan_data_pengguna import simpan_data_pendaftaran

def pendaftaran():
    data_pengguna = muat_data_pengguna()

    while True:
        id_pengguna = input("Masukkan ID Pengguna (unik): ")
        if id_pengguna in data_pengguna:
            print("ID Pengguna sudah terdaftar. Silakan gunakan ID lain.")
        elif not id_pengguna or not id_pengguna.isalnum():
            print("ID Pengguna tidak boleh kosong, mengandung spasi, atau simbol")
        else:
            break

    nama_pengguna = input("Masukkan Nama Pengguna: ").strip()
    while not nama_pengguna or " " in nama_pengguna:
        print("Nama Pengguna tidak boleh kosong atau mengandung spasi")
        nama_pengguna = input("Masukkan Nama Pengguna: ").strip()

    simpan_data_pendaftaran(id_pengguna, nama_pengguna)
    data_pengguna = muat_data_pengguna()
    saldo = 0
    print(f"Pendaftaran berhasil! Akun '{id_pengguna}' telah dibuat dengan saldo awal {saldo} poin.")
    return id_pengguna, saldo