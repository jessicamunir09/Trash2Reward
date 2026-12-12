import unittest
import os

import muat_data_pengguna
import simpan_data_pengguna

from unittest.mock import patch

from cari_pengguna import cari_pengguna
from pengelolaan_saldo_poin import tambah_saldo_poin, kurangi_saldo_poin
from penukaran_poin import penukaran_poin
from penyetoran_sampah import catat_setoran_sampah
from simpan_data_pengguna import simpan_data_pendaftaran, simpan_riwayat_setoran, simpan_riwayat_penukaran
from pendaftaran import pendaftaran

class TestTrash2Reward(unittest.TestCase):
    def setUp(self):
        self.file_tes = "test_data_pengguna.json"
        muat_data_pengguna.nama_file = self.file_tes
        simpan_data_pengguna.nama_file = self.file_tes

        simpan_data_pendaftaran("jessica_01", "Jessica", saldo = 180)

    def tearDown(self):
        if os.path.exists(self.file_tes):
            os.remove(self.file_tes)

    # Test 1
    def test_pendaftaran_dan_cari_pengguna(self):
        simpan_data_pendaftaran("budi_05", "Budi", saldo = 0)
        hasil = cari_pengguna("budi_05")

        self.assertIsNotNone(hasil)
        self.assertEqual(hasil["nama pengguna"], "Budi")
        self.assertEqual(hasil["saldo"], 0)

    def test_cari_pengguna_tidak_ditemukan(self):
        hasil = cari_pengguna("user999")
        self.assertIsNone(hasil)

    # Test 2
    def test_saldo_bertambah(self):
        saldo_baru = tambah_saldo_poin(180, 40)
        self.assertEqual(saldo_baru, 220)

    def test_saldo_berkurang(self):
        saldo_baru = kurangi_saldo_poin(180, 100)
        self.assertEqual(saldo_baru, 80)

    # Test 3
    def test_simpan_riwayat_transaksi(self):
        detail = [("2026-12-10", "plastik", 1.0, 40)]
        simpan_riwayat_setoran("jessica_01", detail, 220)
        simpan_riwayat_penukaran("jessica_01", "RWD03", 200, 20)

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["jessica_01"]["saldo"], 20)
        self.assertEqual(len(data["jessica_01"]["riwayat setoran"]), 1)
        self.assertEqual(len(data["jessica_01"]["riwayat penukaran"]), 1)

    # Test 4 (Input)
    @patch("builtins.input", side_effect=["plastik", "1", "tidak"])
    def test_alur_input_setoran_sampah(self, mock_input):
        catat_setoran_sampah("jessica_01")
        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["jessica_01"]["saldo"], 220)

    @patch("builtins.input", side_effect=["RWD99", "RWD03"])
    def test_penukaran_reward_tidak_valid(self, mock_input):
        penukaran_poin("jessica_01")

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["jessica_01"]["saldo"], 180)
        self.assertEqual(len(data["jessica_01"]["riwayat penukaran"]), 0)

    @patch("builtins.input", side_effect=["RWD03", "RWD01"])
    def test_alur_penukaran_reward_sukses_dan_saldo_berkurang(self, mock_input):
        simpan_data_pendaftaran("jessica_01", "Jessica", saldo = 500)

        # Berhasil
        penukaran_poin("jessica_01")
        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["jessica_01"]["saldo"], 300)
        self.assertEqual(len(data["jessica_01"]["riwayat penukaran"]), 1)

        # Gagal
        penukaran_poin("jessica_01")
        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["jessica_01"]["saldo"], 300)
        self.assertEqual(len(data["jessica_01"]["riwayat penukaran"]), 1)

    @patch("builtins.input", side_effect=["plastik", "1", "ya", "kaleng", "2", "tidak"])
    def test_setoran_sampah_ganda(self, mock_input):
        catat_setoran_sampah("jessica_01")

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["jessica_01"]["saldo"], 320)
        self.assertEqual(len(data["jessica_01"]["riwayat setoran"]), 2)

    @patch("builtins.input", side_effect=["kaca", "kertas", "0", "kertas", "2", "tidak"])
    def test_validasi_input_setoran_tidak_valid(self, mock_input):
        catat_setoran_sampah("jessica_01")

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["jessica_01"]["saldo"], 240)

    @patch("builtins.input", side_effect=["Joni01", "joni 01", "joni@01", "joni_01.a", "Joni"])
    def test_pendaftaran_id_invalid_lalu_valid(self, mock_input):
        hasil_id = pendaftaran()
        self.assertEqual(hasil_id, "joni_01.a")
        self.assertEqual(mock_input.call_count, 5)

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertIn("joni_01.a", data)
        self.assertEqual(data["joni_01.a"]["nama pengguna"], "Joni")
        self.assertEqual(data["joni_01.a"]["saldo"], 0)

    @patch("builtins.input", side_effect=["Budi01", "budi 01", "budi@01", "budi-01"])
    def test_pendaftaran_id_invalid_doang(self, mock_input):
        data_awal = muat_data_pengguna.muat_data_pengguna()

        # Karena semua inputnya gak valid, maka loop akan terus meminta input hingga mock habis (StopIteration)
        with self.assertRaises(StopIteration):
            pendaftaran()

        self.assertEqual(mock_input.call_count, 5)
        # Mastiin bahwa gak ada id valid yang ke simpan di file json
        data_akhir = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data_awal, data_akhir)

    @patch("builtins.input", side_effect=["siti.nur_1", "Siti Nurhaliza"])
    def test_pendaftaran_id_langsung_valid(self, mock_input):
        hasil_id = pendaftaran()
        self.assertEqual(hasil_id, "siti.nur_1")
        self.assertEqual(mock_input.call_count, 2)

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertIn("siti.nur_1", data)
        self.assertEqual(data["siti.nur_1"]["nama pengguna"], "Siti Nurhaliza")
        self.assertEqual(data["siti.nur_1"]["saldo"], 0)


if __name__ == "__main__":
    unittest.main()