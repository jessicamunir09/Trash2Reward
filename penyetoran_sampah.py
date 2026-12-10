from datetime import datetime
from pengelolaan_saldo_poin import pengelolaan_saldo_bertambah
from simpan_data_pengguna import simpan_data_setoran

def setoran_sampah(id_pengguna, saldo):
    poin_diperoleh = 0
    detail_setoran = []
    pilihan_setoran = "ya"

    print("=" * 50)
    print("HALAMAN SETORAN SAMPAH".center(50))
    print("=" * 50)
    print("JENIS SAMPAH YANG DAPAT DITUKAR:")
    print("1. Plastik\n"
          "2. Kertas\n"
          "3. Kaleng\n")
    
    while pilihan_setoran == "ya":
        input_jenis_sampah = input("Masukkan jenis sampah: ").lower()

        if input_jenis_sampah == "plastik":
            nilai_poin_per_kg = 40
        elif input_jenis_sampah == "kertas":
            nilai_poin_per_kg = 30
        elif input_jenis_sampah == "kaleng":
            nilai_poin_per_kg = 50
        else:
            print("Jenis sampah tidak valid!")
            continue

        berat_sampah = float(input("Masukkan berat sampah (kg): "))
        if berat_sampah <= 0:
            print("Berat sampah harus lebih dari 0!")
            continue

        poin_setoran = berat_sampah * nilai_poin_per_kg
        poin_diperoleh += poin_setoran

        waktu_transaksi = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        detail_setoran.append((waktu_transaksi, input_jenis_sampah, berat_sampah, poin_setoran))

        print("\nSetoran berhasil!")
        print("Jenis sampah:", input_jenis_sampah)
        print("Berat sampah:", berat_sampah, "kg")
        print("Poin setoran:", poin_setoran, "poin")

        input_pilihan_setoran = input("\nApakah Anda ingin menyetor sampah lagi? (Ya/Tidak): ").lower()
        while input_pilihan_setoran != "ya" and input_pilihan_setoran != "tidak":
            print("Pilihan tidak valid!")
            input_pilihan_setoran = input("\nApakah Anda ingin menyetor sampah lagi? (Ya/Tidak): ").lower()

        if input_pilihan_setoran == "ya":
            pilihan_setoran = "ya"
        else:
            pilihan_setoran = "tidak"

    print(f"\nTotal poin yang diperoleh dari hasil setoran sampah Anda adalah {poin_diperoleh} poin.")

    saldo = pengelolaan_saldo_bertambah(id_pengguna, poin_diperoleh, saldo)
    simpan_data_setoran(id_pengguna, detail_setoran, saldo)
    return saldo