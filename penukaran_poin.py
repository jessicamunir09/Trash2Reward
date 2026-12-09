from pengelolaan_saldo_poin import pengelolaan_saldo_berkurang
from simpan_data_pengguna import simpan_saldo, simpan_data_penukaran
from muat_data_pengguna import muat_data_pengguna

def penukaran_poin(id_pengguna, saldo):
    harga_reward = 0

    print("=" * 50)
    print("HALAMAN PENUKARAN REWARD".center(50))
    print("=" * 50)
    print(
        "KATALOG REWARD:\n"
        "RWD01 (E-Wallet: Rp 7.000)     : 550 Poin\n"
        "RWD02 (Pulsa: Rp 5.000)        : 500 Poin\n"
        "RWD03 (Uang Tunai: Rp. 2000)   : 200 Poin\n"
    )

    jenis_reward = input("Masukkan kode reward yang ingin ditukar: ").upper()
    if jenis_reward == "RWD01":
        harga_reward = 550
    elif jenis_reward == "RWD02":
        harga_reward = 500
    elif jenis_reward == "RWD03":
        harga_reward = 200
    else:
        print("Jenis reward tidak valid!")

        muat_data_pengguna()

    if saldo >= harga_reward:
        saldo = pengelolaan_saldo_berkurang(id_pengguna, saldo, harga_reward)
        simpan_saldo(id_pengguna, saldo)
        simpan_data_penukaran(id_pengguna, jenis_reward, harga_reward, saldo)

        print("Penukaran berhasil, reward diproses...")
        print("Reward sukses ditukar!")
        print(f"Sisa poin: {saldo}\n")
        print("Terima kasih! Selamat menikmati reward yang telah ditukar!")

    else:
        print("Penukaran tidak berhasil, poin tidak mencukupi!")
        print("Reward gagal ditukar!")
        print(f"Sisa poin: {saldo}\n")
        print("Silakan melakukan setoran sampah untuk mendapatkan poin.")