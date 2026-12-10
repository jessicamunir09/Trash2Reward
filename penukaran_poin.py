from muat_data_pengguna import  muat_data_pengguna
from pengelolaan_saldo_poin import kurangi_saldo_poin
from simpan_data_pengguna import simpan_riwayat_penukaran

def penukaran_poin(id_pengguna):
    print("=" * 50)
    print("HALAMAN PENUKARAN REWARD".center(50))
    print("=" * 50)
    print(
        "KATALOG REWARD:\n"
        "RWD01 (E-Wallet: Rp 7.000)     : 550 Poin\n"
        "RWD02 (Pulsa: Rp 5.000)        : 500 Poin\n"
        "RWD03 (Uang Tunai: Rp. 2000)   : 200 Poin\n"
    )
    
    while True:
        kode_reward = input("Masukkan kode reward yang ingin ditukar: ").strip().upper()
        if kode_reward == "RWD01":
            poin_dibutuhkan = 550
        elif kode_reward == "RWD02":
            poin_dibutuhkan = 500
        elif kode_reward == "RWD03":
            poin_dibutuhkan = 200
        else:
            print("Kode reward tidak valid! Masukkan kode reward sesuai yang ada di katalog reward.")
            continue

        break

    data_pengguna = muat_data_pengguna()
    saldo = data_pengguna[id_pengguna]["saldo"]
    
    if saldo >= poin_dibutuhkan:
        saldo = kurangi_saldo_poin(saldo, poin_dibutuhkan)
        simpan_riwayat_penukaran(id_pengguna, kode_reward, poin_dibutuhkan, saldo)

        print("Penukaran berhasil, reward diproses...")
        print("Reward sukses ditukar!")
        print(f"Sisa poin: {saldo} Poin\n")
        print("Terima kasih! Selamat menikmati reward yang telah ditukar.")

    else:
        print("Penukaran tidak berhasil, poin tidak mencukupi!")
        print("Reward gagal ditukar!")
        print(f"Sisa poin: {saldo} Poin\n")
        print("Silakan melakukan setoran sampah untuk mendapatkan poin.")
    
    return saldo