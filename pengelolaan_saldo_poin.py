from muat_data_pengguna import muat_data_pengguna
from simpan_data_pengguna import simpan_saldo

def pengelolaan_saldo_bertambah(id_pengguna, poin_diperoleh, saldo):
    data_pengguna = muat_data_pengguna()
    saldo_terbaru = data_pengguna[id_pengguna]["saldo"] + poin_diperoleh
    simpan_saldo(id_pengguna, saldo_terbaru)
    return saldo_terbaru

def pengelolaan_saldo_berkurang(id_pengguna, saldo, harga_reward):
    data_pengguna = muat_data_pengguna()
    saldo_terbaru = data_pengguna[id_pengguna]["saldo"]
    saldo_terbaru -= harga_reward
    simpan_saldo(id_pengguna, saldo_terbaru)
    return saldo_terbaru