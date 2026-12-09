# TRASH2REWARD

Program manajemen bank sampah berbasis CLI (*Command Line Interface*) menggunakan Python. Pengguna dapat mendaftarkan akun, menyetorkan sampah (Plastik, Kertas, Kaleng) untuk mengumpulkan poin, serta menukarkan poin dengan berbagai pilihan reward.

## Anggota Kelompok

1. Jessica Munir (2610101001)
2. Gabriel Evan Hasiando Panjaitan (2610101002)
3. Rahmat Nur Fahrudin (2610101003)

## Petunjuk Menjalankan Program

1. Kumpulkan sampah terlebih dahulu (Plastik, Kertas, atau Kaleng).

2. Lalu pengguna diajak untuk memilih kategori *"1. Masuk (Login), apabila sudah memiliki" "2. Daftar (Sign Up), apabila belum memiliki akun "*. 
    - Jika pengguna memilih kategori "1. Masuk (Login), apabila sudah memiliki", maka pengguna harus memasukan id yang sudah terdaftar di dalam program, lalu jika id pengguna tidak di temukan maka pengguna diajak untuk mendaftar *"Apakah Anda ingin mendaftar sekarang? (Ya/Tidak)"* . 
    - Jika pengguna memilih kategori "2. Daftar (Sign Up), apabila belum memiliki akun" maka pengguna harus terlebih dahulu mendaftar dengan memasukan id yang baru dan memassukan nama pengguna.

3. Lalu pengguna diajak untuk memilih "Apakah Anda ingin melanjutkan aktivitas di program Trash2Reward? (Ya/Tidak): "
    - Jika pengguna memilih "ya", maka pengguna diajak untuk *"Masukkan pilihan Anda (1/2/3): "* *"1. Setoran Sampah" "2. Penukaran Reward" "3. Keluar"*
        - Jika pengguna memilih "1. Setoran Sampah maka akan pengguna harus memasukan data seperti "Jenis sampah"(plastik, kertas, atau kaleng), dan "Berat sampah(kg)". Setelah poin dihitung, pengguna akan ditanya "Apakah Anda ingin menyetor sampah lagi? (Ya/Tidak)". Jika sudah selesai menyetor, saldo otomatis bertambah dan program menanyakan "Apakah Anda ingin melanjutkan penukaran reward? (ya/tidak)".
        - Jika pengguna memilih "2. Penukaran Reward, maka program menampilkan daftar reward beserta poin yang dibutuhkan, lalu pengguna memasukkan kode reward yang ingin ditukar. Jika saldo mencukupi, penukaran berhasil dan saldo otomatis berkurang; jika saldo tidak cukup, penukaran dibatalkan.
        - Jika pengguna memilih "3. Keluar", maka pengguna keluar dari menu aktivitas dan program selesai dijalankan.
    - Jika pengguna memilih "tidak", maka program akan berhenti dan keluar.

## Data Contoh

Berikut adalah beberapa skenario data input yang dapat digunakan untuk menguji seluruh fitur program **Trash2Reward** dari awal hingga akhir:

### Skenario 1: Pendaftaran Akun Baru & Setoran Sampah

* **Pilihan Menu Awal:** `2` *(Daftar/Sign Up)*
* **ID Pengguna Baru:** `USER005`
* **Nama Pengguna:** `Budi`
* **Lanjut Aktivitas:** `Ya`
* **Pilih Aktivitas:** `1` *(Setoran Sampah)*
* **Input Setoran 1:**
    * Jenis sampah: `plastik`
    * Berat sampah: `2.5`   *(menghasilkan 100 poin)*
    * Setor sampah lagi?: `ya`
* **Input Setoran 2:**
    * Jenis sampah: `kaleng`
    * Berat sampah: `3` *(menghasilkan 150 poin)*
    * Setor sampah lagi?: `tidak`
* **Hasil yang Diharapkan:** Akun `USER005` tersimpan di `data_pengguna.json` dengan total saldo **250 poin** beserta 2 catatan di `riwayat penyetoran`.

---

### Skenario 2: Login Akun Lama & Penukaran Reward (Berhasil)

* **Pilihan Menu Awal:** `1` *(Masuk/Login)*
* **ID Pengguna:** `USER005`
* **Lanjut Aktivitas:** `Ya`
* **Pilih Aktivitas:** `2` *(Penukaran Reward)*
* **Kode Reward:** `RWD03` *(syarat penukaran 200 poin)*
* **Hasil yang Diharapkan:** Login berhasil, penukaran sukses, sisa saldo berkurang menjadi **50 poin**, dan tercatat di `riwayat penukaran`.

---

### Skenario 3: Penukaran Reward Gagal (Saldo Tidak Mencukupi)

* **Pilihan Menu Awal:** `1` *(Masuk/Login)*
* **ID Pengguna:** `USER005` *(sisa saldo 50 poin)*
* **Lanjut Aktivitas:** `Ya`
* **Pilih Aktivitas:** `2` *(Penukaran Reward)*
* **Kode Reward:** `RWD01` *(syarat penukaran 550 poin)*
* **Hasil yang Diharapkan:** Muncul pesan bahwa penukaran gagal karena poin tidak mencukupi, dan saldo tetap **50 poin**.