
from flask import Flask, jsonify, request

app = Flask(__name__)

# Data awal mahasiswa
mahasiswa = [
    {
        "id": 1,
        "nama": "Budi",
        "nim": "152024001",
        "jurusan": "Informatika"
    },
    {
        "id": 2,
        "nama": "Sari",
        "nim": "152024002",
        "jurusan": "Informatika"
    }
]


# 1. GET - Menampilkan semua mahasiswa
@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200


# 2. GET - Menampilkan mahasiswa berdasarkan ID
@app.route("/mahasiswa/<int:id>", methods=["GET"])
def satu_mahasiswa(id):
    for mhs in mahasiswa:
        if mhs["id"] == id:
            return jsonify(mhs), 200

    return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404


# 3. POST - Menambahkan mahasiswa
@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"pesan": "Data JSON tidak valid"}), 400

    nama = data.get("nama")
    nim = data.get("nim")

    if not nama or not str(nama).strip() or not nim or not str(nim).strip():
        return jsonify({"pesan": "Nama dan NIM wajib diisi"}), 400

    id_baru = max([m["id"] for m in mahasiswa], default=0) + 1

    data_baru = {
        "id": id_baru,
        "nama": nama,
        "nim": nim,
        "jurusan": data.get("jurusan", "Informatika")
    }

    mahasiswa.append(data_baru)

    return jsonify(data_baru), 201


# 4. PUT - Memperbarui mahasiswa
@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def ubah_mahasiswa(id):
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"pesan": "Data JSON tidak valid"}), 400

    for mhs in mahasiswa:
        if mhs["id"] == id:
            if "nama" in data:
                mhs["nama"] = data["nama"]
            if "nim" in data:
                mhs["nim"] = data["nim"]
            if "jurusan" in data:
                mhs["jurusan"] = data["jurusan"]

            return jsonify({
                "pesan": "Data berhasil diperbarui",
                "mahasiswa": mhs
            }), 200

    return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404


# 5. DELETE - Menghapus mahasiswa
@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
    for mhs in mahasiswa:
        if mhs["id"] == id:
            mahasiswa.remove(mhs)
            return jsonify({"pesan": "Mahasiswa berhasil dihapus"}), 200

    return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404


# Menjalankan server Flask
if __name__ == "__main__":
    app.run(debug=True)
