
import requests

BASE_URL = "http://127.0.0.1:5000"


# Fungsi untuk menampilkan semua mahasiswa
def ambil_semua():
    try:
        response = requests.get(BASE_URL + "/mahasiswa", timeout=10)

        if response.status_code == 200:
            data = response.json()

            print("\n=== DAFTAR MAHASISWA ===")
            for mhs in data:
                print("ID      :", mhs["id"])
                print("Nama    :", mhs["nama"])
                print("NIM     :", mhs["nim"])
                print("Jurusan :", mhs["jurusan"])
                print("------------------------")
        else:
            print("Gagal mengambil data.")

    except requests.exceptions.RequestException:
        print("Tidak dapat terhubung ke server API.")


# Fungsi untuk mencari mahasiswa berdasarkan ID
def ambil_satu():
    try:
        id_mahasiswa = input("Masukkan ID mahasiswa: ")

        response = requests.get(
            BASE_URL + "/mahasiswa/" + id_mahasiswa,
            timeout=10
        )

        if response.status_code == 200:
            data = response.json()

            print("\n=== DATA MAHASISWA ===")
            print("ID      :", data["id"])
            print("Nama    :", data["nama"])
            print("NIM     :", data["nim"])
            print("Jurusan :", data["jurusan"])

        elif response.status_code == 404:
            print("Mahasiswa tidak ditemukan.")

    except requests.exceptions.RequestException:
        print("Tidak dapat terhubung ke server API.")


# Fungsi untuk menambahkan mahasiswa
def tambah_mahasiswa():
    try:
        print("\n=== TAMBAH MAHASISWA ===")

        nama = input("Masukkan nama: ")
        nim = input("Masukkan NIM: ")
        jurusan = input("Masukkan jurusan: ")

        data = {
            "nama": nama,
            "nim": nim,
            "jurusan": jurusan
        }

        response = requests.post(
            BASE_URL + "/mahasiswa",
            json=data,
            timeout=10
        )

        if response.status_code == 201:
            print("Mahasiswa berhasil ditambahkan!")
            print(response.json())

        elif response.status_code == 400:
            print("Data tidak valid:", response.json())

    except requests.exceptions.RequestException:
        print("Tidak dapat terhubung ke server API.")


# Fungsi untuk menghapus mahasiswa
def hapus_mahasiswa():
    try:
        print("\n=== HAPUS MAHASISWA ===")

        id_mahasiswa = input("Masukkan ID mahasiswa: ")

        response = requests.delete(
            BASE_URL + "/mahasiswa/" + id_mahasiswa,
            timeout=10
        )

        if response.status_code == 200:
            print("Mahasiswa berhasil dihapus.")

        elif response.status_code == 404:
            print("Mahasiswa tidak ditemukan.")

    except requests.exceptions.RequestException:
        print("Tidak dapat terhubung ke server API.")


# Program utama
while True:
    print("\n===== MENU API MAHASISWA =====")
    print("1. Tampilkan semua mahasiswa")
    print("2. Cari mahasiswa berdasarkan ID")
    print("3. Tambah mahasiswa")
    print("4. Hapus mahasiswa")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        ambil_semua()

    elif pilihan == "2":
        ambil_satu()

    elif pilihan == "3":
        tambah_mahasiswa()

    elif pilihan == "4":
        hapus_mahasiswa()

    elif pilihan == "5":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
