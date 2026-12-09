from muat_data_pengguna import muat_data_pengguna

def cari_pengguna(id_pengguna):
    data_pengguna = muat_data_pengguna()
    return data_pengguna.get(id_pengguna)