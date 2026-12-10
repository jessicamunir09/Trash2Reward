from cari_pengguna import cari_pengguna
from pendaftaran import pendaftaran
from penyetoran_sampah import catat_setoran_sampah
from penukaran_poin import penukaran_poin

def main():
    print("========== TRASH2REWARD PROGRAM ==========".center(50))
    print("Selamat datang di program Trash2Reward!".center(50))
    print("Program ini bertujuan untuk mengelola sampah dan menukarnya dengan reward menarik.".center(50))

    print("=" * 50)
    print("HALAMAN LOGIN/DAFTAR".center(50))
    print("=" * 50)
    print("1. Masuk (Login), apabila sudah memiliki akun\n"
          "2. Daftar (Sign Up), apabila belum memiliki akun\n")
    pilihan_login = input("Masukkan pilihan Anda (1/2): ").strip()
    while pilihan_login not in ("1", "2"):
        print("Pilihan tidak valid! Silakan ketik 1 untuk login atau ketik 2 untuk daftar")
        pilihan_login = input("Masukkan pilihan Anda (1/2): ").strip()

    if pilihan_login == "1":
        print("=" * 50)
        print("LOGIN".center(50))
        print("=" * 50)
        print("Silakan masukkan ID Pengguna Anda untuk masuk ke akun Anda.")
        id_pengguna = input("ID Pengguna: ").strip()
        pengguna_terdaftar = cari_pengguna(id_pengguna)

        if pengguna_terdaftar:
            saldo = pengguna_terdaftar['saldo']
            print("LOGIN BERHASIL!")
            print(f"Selamat datang, {pengguna_terdaftar['nama pengguna']}!")
            print(f"Saldo poin Anda: {saldo}")
        else:
            print("LOGIN GAGAL! Pengguna tidak ditemukan. Silakan melakukan pendaftaran akun terlebih dahulu")
            jawaban_daftar = input("Apakah Anda ingin mendaftar sekarang? (Ya/Tidak): ").strip().lower()
            while jawaban_daftar not in ("ya", "tidak"):
                print("Jawaban tidak valid! Silakan ketik Ya atau Tidak")
                jawaban_daftar = input("Apakah Anda ingin mendaftar sekarang? (Ya/Tidak): ").strip().lower()

            if jawaban_daftar == "ya":
                id_pengguna, saldo = pendaftaran()
            if jawaban_daftar == "tidak":
                print("Terima kasih telah menggunakan program Trash2Reward!")
                return

    elif pilihan_login == "2":
        id_pengguna, saldo = pendaftaran()

    while True:
        jawaban_lanjut_aktivitas = input("\nApakah Anda ingin melanjutkan aktivitas di program Trash2Reward? (Ya/Tidak): ").strip().lower()
        while jawaban_lanjut_aktivitas not in ("ya", "tidak"):
            print("Jawaban tidak valid! Silakan ketik Ya atau Tidak")
            jawaban_lanjut_aktivitas = input("\nApakah Anda ingin melanjutkan aktivitas di program Trash2Reward? (Ya/Tidak): ").strip().lower()
    
        if jawaban_lanjut_aktivitas == "ya":
            print("=" * 50)
            print("HALAMAN AKTIVITAS".center(50))
            print("=" * 50)
            print("1. Setoran Sampah\n"
                  "2. Penukaran Reward\n"
                  "3. Keluar\n")
            pilihan_aktivitas = input("Masukkan pilihan Anda (1/2/3): ").strip()
            while pilihan_aktivitas not in ("1", "2", "3"):
                print("Pilihan tidak valid! Silakan ketik 1, 2, atau 3.")
                pilihan_aktivitas = input("Masukkan pilihan Anda (1/2/3): ").strip()

            if pilihan_aktivitas == "1":
                saldo = catat_setoran_sampah(id_pengguna)
                print("=" * 50)
                print("HALAMAN LANJUTAN SETORAN".center(50))
                print("=" * 50)
                jawaban_lanjut_penukaran = input("Apakah Anda ingin melanjutkan penukaran reward? (ya/tidak): ").strip().lower()
                while jawaban_lanjut_penukaran not in ("ya", "tidak"):
                    print("Jawaban tidak valid! Silakan ketik Ya atau Tidak.")
                    jawaban_lanjut_penukaran = input("Apakah Anda ingin melanjutkan penukaran reward? (ya/tidak): ").strip().lower()
            
                    if jawaban_lanjut_penukaran == "ya":
                        saldo = penukaran_poin(id_pengguna)
                    elif jawaban_lanjut_penukaran == "tidak":
                        print("Terima kasih telah menyetor sampah di Trash2Reward!")
                        break

            elif pilihan_aktivitas == "2":
                saldo = penukaran_poin(id_pengguna)

            elif pilihan_aktivitas == "3":
                print("Terima kasih telah menggunakan program Trash2Reward!")
                break

        else:
            print("Terima kasih telah menggunakan program Trash2Reward!")
            break

if __name__ == "__main__":
    main()