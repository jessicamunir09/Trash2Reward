from muat_data_pengguna import muat_data_pengguna
from simpan_data_pengguna import simpan_data_pendaftaran

def pendaftaran():
    data_pengguna = muat_data_pengguna()

    print("=" * 50)
    print("HALAMAN PENDAFTARAN".center(50))
    print("=" * 50)

    while True:
        id_pengguna = input("Masukkan ID Pengguna (unik): ").strip()
        if not id_pengguna:
            print("ID Pengguna tidak boleh kosong.")
        elif id_pengguna in data_pengguna:
            print("ID Pengguna sudah terdaftar. Silakan gunakan ID lain.")
        elif any(char.isupper() for char in id_pengguna):
            print("ID Pengguna tidak boleh menggunakan huruf kapital.")
        elif not all(char.isalnum() or char in "_." for char in id_pengguna):
            print("ID Pengguna tidak boleh mengandung spasi atau simbol yang tidak diizinkan.")
        else:
            break

    nama_pengguna = input("Masukkan Nama Pengguna: ").strip()
    while not nama_pengguna:
        print("Nama Pengguna tidak boleh kosong.")
        nama_pengguna = input("Masukkan Nama Pengguna: ").strip()

    saldo_awal = 0
    simpan_data_pendaftaran(id_pengguna, nama_pengguna, saldo_awal)
    print(f"Pendaftaran berhasil! Akun '{id_pengguna}' telah dibuat dengan saldo awal {saldo_awal} poin.")
    return id_pengguna, saldo_awal