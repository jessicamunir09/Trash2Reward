from datetime import datetime
from muat_data_pengguna import muat_data_pengguna
from pengelolaan_saldo_poin import tambah_saldo_poin
from simpan_data_pengguna import simpan_riwayat_setoran

def catat_setoran_sampah(id_pengguna):
    data_pengguna = muat_data_pengguna()
    saldo = data_pengguna[id_pengguna]["saldo"]

    poin_diperoleh = 0
    detail_setoran = []

    print("=" * 50)
    print("HALAMAN SETORAN SAMPAH".center(50))
    print("=" * 50)
    print("JENIS SAMPAH YANG DAPAT DITUKAR:")
    print("1. Plastik (40 Poin/kg)\n"
          "2. Kertas (30 Poin/kg)\n"
          "3. Kaleng (50 Poin/kg)\n")
    
    while True:
        jenis_sampah = input("Masukkan jenis sampah: ").strip().lower()

        if jenis_sampah == "plastik":
            poin_per_kg = 40
        elif jenis_sampah == "kertas":
            poin_per_kg = 30
        elif jenis_sampah == "kaleng":
            poin_per_kg = 50
        else:
            print("Jenis sampah tidak valid! Masukkan jenis sampah yang bisa ditukar (Plastik/Kertas/Kaleng)")
            continue

        while True:
            try:
                berat_sampah = float(input("Masukkan berat sampah (kg): ").strip())
                if berat_sampah <= 0:
                    print("Berat sampah harus lebih dari 0!")
                    continue
                break
            except ValueError:
                print("Berat harus berupa angka. Silakan coba lagi.")

        poin_per_setoran = berat_sampah * poin_per_kg
        poin_diperoleh += poin_per_setoran

        waktu_transaksi = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        detail_setoran.append((waktu_transaksi, jenis_sampah, berat_sampah, poin_per_setoran))

        print("\nSetoran berhasil!")
        print("Jenis sampah:", jenis_sampah)
        print("Berat sampah:", berat_sampah, "kg")
        print("Poin setoran:", poin_per_setoran, "poin")

        jawaban_lanjut_setoran = input("\nApakah Anda ingin menyetor sampah lagi? (Ya/Tidak): ").strip().lower()
        while jawaban_lanjut_setoran not in ("ya", "tidak"):
            print("Jawaban tidak valid! Masukkan jawaban Ya atau Tidak.")
            jawaban_lanjut_setoran = input("\nApakah Anda ingin menyetor sampah lagi? (Ya/Tidak): ").strip().lower()

        if jawaban_lanjut_setoran == "tidak":
            break

    saldo = tambah_saldo_poin(saldo, poin_diperoleh)
    simpan_riwayat_setoran(id_pengguna, detail_setoran, saldo)

    print(f"\nTotal poin yang diperoleh dari hasil setoran sampah Anda adalah {poin_diperoleh} poin.")
    print(f"Saldo terbaru Anda: {saldo} poin.")

    return saldo