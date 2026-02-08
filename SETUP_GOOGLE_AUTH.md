# Cara Mendapatkan Google Client ID

Panduan ini menjelaskan langkah-langkah untuk mendapatkan **Google Client ID** agar fitur login Google dapat digunakan (atau dikonfigurasi) dalam aplikasi ini.

## Langkah 1: Buat Proyek di Google Cloud Console

1.  Buka [Google Cloud Console](https://console.cloud.google.com/).
2.  Login dengan akun Google Anda.
3.  Klik dropdown proyek di bagian atas halaman (di sebelah logo Google Cloud).
4.  Klik **New Project** (Proyek Baru).
5.  Beri nama proyek Anda (misalnya `E-Mading-App`) dan klik **Create**.

## Langkah 2: Konfigurasi OAuth Consent Screen

Sebelum membuat kredensial, Anda perlu mengatur tampilan izin yang akan dilihat pengguna.

1.  Di menu sebelah kiri, pilih **APIs & Services** > **OAuth consent screen**.
2.  Pilih **External** (jika ingin bisa diakses oleh siapa saja dengan akun Google) atau **Internal** (hanya untuk organisasi G-Suite Anda). Untuk tes pribadi, pilih **External**.
3.  Klik **Create**.
4.  Isi informasi wajib:
    *   **App Information**: Nama aplikasi (misal: E-Mading), Email support.
    *   **Developer Contact Information**: Email Anda.
5.  Klik **Save and Continue**.
6.  (Opsional) Di bagian **Scopes**, Anda bisa melewatinya (klik Save and Continue) karena kita hanya butuh profil dasar (email/profile) yang biasanya aktif secara default.
7.  (Penting) Di bagian **Test Users**:
    *   Klik **Add Users**.
    *   Masukkan alamat email Google Anda sendiri (dan email lain yang ingin Anda gunakan untuk tes).
    *   *Catatan: Jika aplikasi masih mode "Testing", hanya user yang terdaftar di sini yang bisa login.*
8.  Klik **Save and Continue**.

## Langkah 3: Membuat Credentials (Client ID)

1.  Di menu sebelah kiri, pilih **Credentials**.
2.  Klik **+ CREATE CREDENTIALS** di bagian atas, lalu pilih **OAuth client ID**.
3.  Di bagian **Application type**, pilih **Desktop app** (karena ini adalah aplikasi Python/PyQt desktop).
4.  Beri nama (misalnya `E-Mading Desktop Client`).
5.  Klik **Create**.

## Langkah 4: Dapatkan Client ID dan Client Secret

1.  Setelah klik Create, akan muncul popup "OAuth client created".
2.  Salin kode **Your Client ID** (biasanya berakhiran `.apps.googleusercontent.com`).
3.  Salin kode **Your Client Secret** (simpan dengan aman).
4.  Klik **OK**.

## Langkah 5: Masukkan ke Config Aplikasi

1.  Buka file `config.py` di folder proyek `E-Mading`.
2.  Cari variabel `GOOGLE_CLIENT_ID` dan `GOOGLE_CLIENT_SECRET`.
3.  Ganti nilai placeholder dengan nilai yang Anda dapatkan tadi.

Contoh:
```python
# config.py

GOOGLE_CLIENT_ID = "123456789-abcdefghijklmn.apps.googleusercontent.com"
GOOGLE_CLIENT_SECRET = "GOCSPX-xyz123abc..."
```

> **Catatan Penting**: Saat ini aplikasi E-Mading masih menggunakan mode simulasi untuk login Google. Mengisi Client ID akan menghilangkan peringatan "Configuration Missing", namun integrasi penuh (membuka browser untuk login) memerlukan implementasi library `google-auth` tambahan.
