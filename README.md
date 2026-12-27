# REST API Data Mahasiswa

## Identitas Mahasiswa
- **Nama:** Chandra Kirana Irawan
- **NIM:** 152023071
- **Program Studi:** Informatika
- **Mata Kuliah:** Pemrograman Dasar

## Deskripsi Project
Project ini merupakan implementasi REST API sederhana menggunakan Python dan Flask untuk mengelola data mahasiswa.

API ini memiliki fitur CRUD (Create, Read, Update, Delete), yaitu menambahkan, menampilkan, memperbarui, dan menghapus data mahasiswa.

Program client menggunakan library Requests untuk berkomunikasi dengan server API.

## Teknologi yang Digunakan
- Python
- Flask
- Requests
- Git
- GitHub

## Struktur Folder
```text
tugas-api-github-152023071/
├── app.py
├── client.py
├── README.md
├── .gitignore
└── venv/
```

## Daftar Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/mahasiswa` | Menampilkan seluruh data mahasiswa |
| GET | `/mahasiswa/<id>` | Mencari mahasiswa berdasarkan ID |
| POST | `/mahasiswa` | Menambahkan data mahasiswa |
| PUT | `/mahasiswa/<id>` | Memperbarui data mahasiswa |
| DELETE | `/mahasiswa/<id>` | Menghapus data mahasiswa |

## Cara Menjalankan Project

### 1. Clone Repository
```bash
git clone https://github.com/Chenn11/tugas-api-github-152023071.git
cd tugas-api-github-152023071
```

### 2. Membuat Virtual Environment
```bash
python -m venv venv
```

### 3. Mengaktifkan Virtual Environment
Untuk Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Library
```bash
pip install flask requests
```

### 5. Menjalankan Server API
```bash
python app.py
```

Server akan berjalan pada:
```text
http://127.0.0.1:5000
```

### 6. Menjalankan Program Client
Buka terminal baru, aktifkan virtual environment, kemudian jalankan:
```bash
python client.py
```

## Fitur Program
1. Menampilkan seluruh data mahasiswa.
2. Mencari mahasiswa berdasarkan ID.
3. Menambahkan data mahasiswa.
4. Menghapus data mahasiswa.
5. Memperbarui data melalui endpoint PUT API.

## Penyimpanan Data
Data mahasiswa disimpan sementara menggunakan list Python, sehingga data akan kembali ke kondisi awal ketika server dijalankan ulang.

## Repository
[GitHub - tugas-api-github-152023071](https://github.com/Chenn11/tugas-api-github-152023071)