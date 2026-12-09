import json
from datetime import datetime
from muat_data_pengguna import muat_data_pengguna, nama_file

def tulis_data(data_pengguna):
    with open(nama_file, "w", encoding = "utf-8") as file:
        json.dump(data_pengguna, file, indent = 4)

def simpan_data_pendaftaran(id_pengguna, nama_pengguna, saldo_awal = 0):
    data_pengguna = muat_data_pengguna()

    data_pengguna[id_pengguna] = {
        "nama pengguna": nama_pengguna,
        "saldo": saldo_awal,
        "riwayat penyetoran": [],
        "riwayat penukaran": []
    }
    tulis_data(data_pengguna)

def simpan_saldo(id_pengguna, saldo):
    data_pengguna = muat_data_pengguna()
    data_pengguna[id_pengguna]["saldo"] = saldo
    tulis_data(data_pengguna)

def simpan_data_setoran(id_pengguna, detail_setoran, saldo):
    data_pengguna = muat_data_pengguna()

    data_pengguna[id_pengguna]["saldo"] = saldo

    for waktu, jenis, berat, poin in detail_setoran:
        data_pengguna[id_pengguna].setdefault("riwayat penyetoran", []).append({
            "tanggal dan waktu transaksi": waktu,
            "jenis sampah": jenis,
            "berat sampah (kg)": berat,
            "poin setoran": poin
        })
    tulis_data(data_pengguna)

def simpan_data_penukaran(id_pengguna, jenis_reward, harga_reward, saldo):
    data_pengguna = muat_data_pengguna()

    data_pengguna[id_pengguna]["saldo"] = saldo

    data_pengguna[id_pengguna].setdefault("riwayat penukaran", []).append({
        "tanggal dan waktu transaksi": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "jenis reward": jenis_reward,
        "poin ditukar": harga_reward,
        "sisa saldo": saldo
    })
    tulis_data(data_pengguna)