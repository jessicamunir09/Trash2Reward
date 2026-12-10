import sys
from cari_pengguna import cari_pengguna
from pendaftaran import pendaftaran
from penyetoran_sampah import setoran_sampah
from penukaran_poin import penukaran_poin

print("========== TRASH2REWARD PROGRAM ==========".center(50))
print("Selamat datang di program Trash2Reward!".center(50))
print("Program ini bertujuan untuk mengelola sampah dan menukarnya dengan reward menarik.".center(50))

print("=" * 50)
print("HALAMAN LOGIN/DAFTAR".center(50))
print("=" * 50)
print("1. Masuk (Login), apabila sudah memiliki akun\n"
      "2. Daftar (Sign Up), apabila belum memiliki akun\n")
pilihan_masuk = input("Masukkan pilihan Anda (1/2): ")

if pilihan_masuk == "1":
    print("=" * 50)
    print("LOGIN".center(50))
    print("=" * 50)
    print("Silakan masukkan ID Pengguna Anda untuk masuk ke akun Anda.")
    id_pengguna = input("ID Pengguna: ")
    pengguna_terdaftar = cari_pengguna(id_pengguna)

    if pengguna_terdaftar:
        saldo = pengguna_terdaftar["saldo"]
        print("LOGIN BERHASIL!")
        print(f"Selamat datang, {pengguna_terdaftar["nama pengguna"]}!")
        print(f"Saldo poin Anda: {saldo}")
    else:
        print("LOGIN GAGAL!")
        print("Pengguna tidak ditemukan. Silakan daftar terlebih dahulu.")
        jawaban_daftar = input("Apakah Anda ingin mendaftar sekarang? (Ya/Tidak): ")
        if jawaban_daftar.lower() == "ya":
            id_pengguna, saldo = pendaftaran()
        else:
            print("Terima kasih telah menggunakan program Trash2Reward!")
            sys.exit()

elif pilihan_masuk == "2":
    id_pengguna, saldo = pendaftaran()

else:
    print("Pilihan tidak valid! Silakan pilih 1 atau 2.")
    sys.exit()

pertanyaan_aktivitas = input("\nApakah Anda ingin melanjutkan aktivitas di program Trash2Reward? (Ya/Tidak): ")
if pertanyaan_aktivitas.lower() == "ya":
    print("=" * 50)
    print("HALAMAN AKTIVITAS".center(50))
    print("=" * 50)
    print("1. Setoran Sampah\n"
          "2. Penukaran Reward\n"
          "3. Keluar\n")
    pilihan_aktivitas = input("Masukkan pilihan Anda (1/2/3): ")

    if pilihan_aktivitas == "1":
        saldo = setoran_sampah(id_pengguna, saldo)
        print("=" * 50)
        print("HALAMAN LANJUTAN DARI SETORAN".center(50))
        print("=" * 50)
        pilihan_penukaran = input("Apakah Anda ingin melanjutkan penukaran reward? (ya/tidak): ").lower()
        if pilihan_penukaran == "ya":
            penukaran_poin(id_pengguna, saldo)
        else:
            print("Terimakasih sudah menyetor sampah di Trash2Reward!")

    elif pilihan_aktivitas == "2":
        penukaran_poin(id_pengguna, saldo)
        print("Terimakasih sudah menggunakan program Trash2Reward!")
    else:
        sys.exit()