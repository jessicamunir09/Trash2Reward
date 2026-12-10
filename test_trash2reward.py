import unittest
import os

import muat_data_pengguna
import simpan_data_pengguna

from unittest.mock import patch

from cari_pengguna import cari_pengguna
from pengelolaan_saldo_poin import (
    pengelolaan_saldo_berkurang,
    pengelolaan_saldo_bertambah
)
from penukaran_poin import penukaran_poin
from penyetoran_sampah import setoran_sampah
from simpan_data_pengguna import (
    simpan_data_pendaftaran,
    simpan_data_setoran,
    simpan_data_penukaran
)

class TestTrash2Reward(unittest.TestCase):
    def setUp(self):
        self.file_tes = "test_data_pengguna.json"
        muat_data_pengguna.nama_file = self.file_tes
        simpan_data_pengguna.nama_file = self.file_tes

        simpan_data_pendaftaran("USER001", "Jessica", saldo_awal=180)

    def tearDown(self):
        if os.path.exists(self.file_tes):
            os.remove(self.file_tes)

    # Test 1
    def test_pendaftaran_dan_cari_pengguna(self):
        simpan_data_pendaftaran("USER005", "Budi", saldo_awal=0)
        hasil = cari_pengguna("USER005")

        self.assertIsNotNone(hasil)
        self.assertEqual(hasil["nama pengguna"], "Budi")
        self.assertEqual(hasil["saldo"], 0)

    def test_cari_pengguna_tidak_ditemukan(self):
        hasil = cari_pengguna("USER999")
        self.assertIsNone(hasil)

    # Test 2
    def test_saldo_bertambah(self):
        saldo_baru = pengelolaan_saldo_bertambah("USER001", 40, 180)
        self.assertEqual(saldo_baru, 220)

    def test_saldo_berkurang(self):
        saldo_baru = pengelolaan_saldo_berkurang("USER001", 180, 100)
        self.assertEqual(saldo_baru, 80)

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["USER001"]["saldo"], 80)

    # Test 3
    def test_simpan_riwayat_transaksi(self):
        detail = [("2026-12-10", "plastik", 1.0, 40)]
        simpan_data_setoran("USER001", detail, 220)
        simpan_data_penukaran("USER001", "RWD03", 200, 20)

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["USER001"]["saldo"], 20)
        self.assertEqual(len(data["USER001"]["riwayat penyetoran"]), 1)
        self.assertEqual(len(data["USER001"]["riwayat penukaran"]), 1)

    # Test 4 (Input)
    @patch("builtins.input", side_effect=["plastik", "1", "tidak"])
    def test_alur_input_setoran_sampah(self, mock_input):
        saldo_akhir = setoran_sampah("USER001", 180)
        self.assertEqual(saldo_akhir, 220)


    @patch("builtins.input", side_effect=["RWD99"])
    def test_penukaran_reward_tidak_valid(self, mock_input):
        penukaran_poin("USER001", 180)


        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["USER001"]["saldo"], 180)
        self.assertEqual(len(data["USER001"]["riwayat penukaran"]), 0)


    @patch("builtins.input", side_effect=["RWD03", "RWD01"])
    def test_alur_penukaran_reward_sukses_dan_saldo_berkurang(self, mock_input):
        pengelolaan_saldo_bertambah("USER001", 320, 180)

        # Berhasil
        penukaran_poin("USER001", 500)
        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["USER001"]["saldo"], 300)
        self.assertEqual(len(data["USER001"]["riwayat penukaran"]), 1)

        # Gagal
        penukaran_poin("USER001", 500)
        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(data["USER001"]["saldo"], 300)
        self.assertEqual(len(data["USER001"]["riwayat penukaran"]), 1)


    @patch("builtins.input", side_effect=["plastik", "1", "ya", "kaleng", "2", "tidak"])
    def test_setoran_sampah_ganda(self, mock_input):
        saldo_akhir = setoran_sampah("USER001", 180)
        self.assertEqual(saldo_akhir, 320)

        data = muat_data_pengguna.muat_data_pengguna()
        self.assertEqual(len(data["USER001"]["riwayat penyetoran"]), 2)


    @patch("builtins.input", side_effect=["kaca", "kertas", "0", "kertas", "2", "tidak"])
    def test_validasi_input_setoran_tidak_valid(self, mock_input):
        saldo_akhir = setoran_sampah("USER001", 180)
        self.assertEqual(saldo_akhir, 240)

if __name__ == "__main__":
    unittest.main()