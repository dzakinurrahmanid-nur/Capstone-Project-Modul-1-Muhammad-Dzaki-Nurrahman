# SISTEM INFORMASI LAYANAN PENGUJIAN MATERIAL
# METAL INDUSTRIES DEVELOPMENT CENTER (MIDC)
# Capstone Modul 1 by Muhammad Dzaki Nurrahman


layanan = [
    {"id": 1, "nama": "Pengujian Komposisi Kimia", "kategori": "Kimia", "harga": 500000, "status": "Aktif"},
    {"id": 2, "nama": "Pengujian Kekerasan Material", "kategori": "Mekanik", "harga": 400000, "status": "Aktif"},
    {"id": 3, "nama": "Pengujian Tarik Material", "kategori": "Mekanik", "harga": 650000, "status": "Aktif"},
    {"id": 4, "nama": "Pengujian Struktur Mikro", "kategori": "Metalografi", "harga": 550000, "status": "Aktif"},
    {"id": 5, "nama": "Pengujian Material Logam", "kategori": "Material", "harga": 700000, "status": "Aktif"}
]

pengajuan = [
    {"id": 1, "pemohon": "PT Maju Jaya", "kontak": "081234567890", "material": "Baja Karbon",
     "id_layanan": 1, "nama_layanan": "Pengujian Komposisi Kimia", "status": "Menunggu"},
    {"id": 2, "pemohon": "PT Sinar Logam", "kontak": "sinarlogam@email.com", "material": "Besi Cor",
     "id_layanan": 2, "nama_layanan": "Pengujian Kekerasan Material", "status": "Diproses"},
    {"id": 3, "pemohon": "CV Teknik Mandiri", "kontak": "081298765432", "material": "Aluminium",
     "id_layanan": 3, "nama_layanan": "Pengujian Tarik Material", "status": "Selesai"},
    {"id": 4, "pemohon": "PT Industri Nusantara", "kontak": "industri@gmail.com", "material": "Stainless Steel",
     "id_layanan": 4, "nama_layanan": "Pengujian Struktur Mikro", "status": "Perlu Revisi"},
    {"id": 5, "pemohon": "CV Baja Sejahtera", "kontak": "081355667788", "material": "Baja Paduan",
     "id_layanan": 5, "nama_layanan": "Pengujian Material Logam", "status": "Ditolak"}
]

daftar_status = ["Menunggu", "Diproses", "Perlu Revisi", "Disetujui", "Ditolak", "Selesai"]

def input_angka(pesan):
    while True:
        try:
            angka = int(input(pesan))
            return angka
        except ValueError:
            print("Masukkan angka yang sesuai.")

def cari_data(daftar, id_data):
    for data in daftar:
        if data["id"] == id_data:
            return data
    return None

def tampilkan_detail_layanan(data):
    print("ID:", data["id"])
    print("Nama:", data["nama"])
    print("Kategori:", data["kategori"])
    print("Harga: Rp", format(data["harga"], ","))
    print("Status:", data["status"])
    print("-" * 40)

def read_menu():
    while True:
        print("\n===== READ MENU (DATA LAYANAN) =====")
        print("1. Tampilkan Semua Data")
        print("2. Cari Data Berdasarkan ID")
        print("3. Kembali ke Menu Utama")

        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            if len(layanan) == 0:
                print("Data tidak ada.")
            else:
                print("\n===== SELURUH DATA LAYANAN =====")
                for data in layanan:
                    tampilkan_detail_layanan(data)

        elif pilihan == "2":
            if len(layanan) == 0:
                print("Data tidak ada.")
            else:
                id_data = input_angka("Masukkan ID layanan: ")
                data = cari_data(layanan, id_data)

                if data is None:
                    print("Data tidak ada.")
                else:
                    print("\n===== DATA DITEMUKAN =====")
                    tampilkan_detail_layanan(data)

        elif pilihan == "3":
            break

        else:
            print("Pilihan tidak valid. Masukkan angka 1 sampai 3.")

        input("Tekan Enter untuk kembali ke Read Menu...")

def create_menu():
    while True:
        print("\n===== CREATE MENU (TAMBAH DATA) =====")
        print("1. Tambah Data Layanan")
        print("2. Kembali ke Menu Utama")

        pilihan = input("Pilih menu (1-2): ")

        if pilihan == "1":
            id_baru = input_angka("Masukkan ID layanan (Primary Key): ")

            data_lama = cari_data(layanan, id_baru)

            if data_lama is not None:
                print("Data tersebut sudah ada. ID tersebut sudah digunakan.")
            else:
                print("\nMasukkan data layanan")
                nama = input("Nama layanan: ").strip()
                kategori = input("Kategori: ").strip()
                harga = input_angka("Harga (Rp): ")

                if nama == "" or kategori == "":
                    print("Nama dan kategori tidak boleh kosong.")
                elif harga < 0:
                    print("Harga tidak boleh kurang dari 0.")
                else:
                    data_baru = {
                        "id": id_baru,
                        "nama": nama,
                        "kategori": kategori,
                        "harga": harga,
                        "status": "Aktif"
                    }

                    print("\nData yang akan disimpan:")
                    tampilkan_detail_layanan(data_baru)
                    simpan = input("Simpan data? (ya/tidak): ").strip().lower()

                    if simpan == "ya":
                        layanan.append(data_baru)
                        print("Data berhasil disimpan.")
                    else:
                        print("Penyimpanan data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan tidak valid. Masukkan angka 1 atau 2.")

        input("Tekan Enter untuk kembali ke Create Menu...")

def update_menu():
    while True:
        print("\n===== UPDATE MENU (UBAH DATA) =====")
        print("1. Update Data Layanan")
        print("2. Kembali ke Menu Utama")

        pilihan = input("Pilih menu (1-2): ")

        if pilihan == "1":
            id_data = input_angka("Masukkan ID layanan (Primary Key): ")
            data = cari_data(layanan, id_data)

            if data is None:
                print("Data yang kamu cari tidak ada")
            else:
                print("\n===== DATA DITEMUKAN =====")
                tampilkan_detail_layanan(data)

                lanjut = input("Lanjutkan update? (ya/tidak): ").strip().lower()

                if lanjut == "ya":
                    print("\nKolom yang dapat diubah:")
                    print("1. nama")
                    print("2. kategori")
                    print("3. harga")
                    print("4. status")

                    kolom_pilihan = input("Masukkan nama kolom yang ingin diubah: ").strip().lower()

                    kolom_valid = ["nama", "kategori", "harga", "status"]

                    if kolom_pilihan not in kolom_valid:
                        print("Nama kolom tidak ditemukan.")
                    else:
                        nilai_baru = input("Masukkan nilai baru: ").strip()

                        if nilai_baru == "":
                            print("Nilai baru tidak boleh kosong.")
                        else:
                            if kolom_pilihan == "harga":
                                try:
                                    nilai_baru = int(nilai_baru)
                                    if nilai_baru < 0:
                                        print("Harga tidak boleh negatif.")
                                        nilai_baru = None
                                except ValueError:
                                    print("Harga harus berupa angka.")
                                    nilai_baru = None

                            elif kolom_pilihan == "status":
                                if nilai_baru.lower() == "aktif":
                                    nilai_baru = "Aktif"
                                elif nilai_baru.lower() == "nonaktif":
                                    nilai_baru = "Nonaktif"
                                else:
                                    print("Status harus Aktif atau Nonaktif.")
                                    nilai_baru = None

                            if nilai_baru is not None:
                                print("\nData sebelum update:")
                                tampilkan_detail_layanan(data)
                                print("Kolom:", kolom_pilihan)
                                print("Nilai baru:", nilai_baru)

                                konfirmasi = input("Perbarui data? (ya/tidak): ").strip().lower()

                                if konfirmasi == "ya":
                                    data[kolom_pilihan] = nilai_baru
                                    print("Data berhasil diperbarui")
                                else:
                                    print("Perubahan data dibatalkan.")
                else:
                    print("Update dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan tidak valid. Masukkan angka 1 atau 2.")

        input("Tekan Enter untuk kembali ke Update Menu...")

def delete_menu():
    while True:
        print("\n===== DELETE MENU =====")
        print("1. Hapus Data Layanan")
        print("2. Kembali ke Menu Utama")

        pilihan = input("Pilih menu (1-2): ")

        if pilihan == "1":
            id_data = input_angka("Masukkan ID layanan (Primary Key): ")
            data = cari_data(layanan, id_data)

            if data is None:
                print("Data yang kamu cari tidak tersedia")
            else:
                print("\n===== DATA YANG AKAN DIHAPUS =====")
                tampilkan_detail_layanan(data)

                # Fitur tambahan: data layanan yang sudah dipakai pengajuan
                # tidak dapat dihapus agar relasi data tetap terjaga.
                sedang_digunakan = False
                for item in pengajuan:
                    if item["id_layanan"] == id_data:
                        sedang_digunakan = True
                        break

                if sedang_digunakan:
                    print("Layanan tidak bisa dihapus karena sudah digunakan dalam pengajuan.")
                else:
                    print("\nMenu konfirmasi penghapusan")
                    hapus = input("Delete data? (ya/tidak): ").strip().lower()

                    if hapus == "ya":
                        layanan.remove(data)
                        print("Data berhasil dihapus.")
                    else:
                        print("Penghapusan data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan tidak valid. Masukkan angka 1 atau 2.")

        input("Tekan Enter untuk kembali ke Delete Menu...")

def cari_layanan():
    kata = input("Masukkan Nama layanan: ").strip().lower()
    ditemukan = False

    for data in layanan:
        if kata in data["nama"].lower() :
            tampilkan_detail_layanan(data)
            ditemukan = True

    if not ditemukan:
        print("Nama Layanan tersebut tidak ditemukan.")

def filter_kategori():
    kategori = input("Kategori yang dicari: ").strip().lower()
    ditemukan = False

    for data in layanan:
        if data["kategori"].lower() == kategori:
            tampilkan_detail_layanan(data)
            ditemukan = True

    if not ditemukan:
        print("Kategori tidak ditemukan.")

def ajukan_pengujian():
    print("\n--- PENGAJUAN PENGUJIAN ---")
    if len(layanan) == 0:
        print("Belum ada layanan yang tersedia.")
        return

    print("\nDaftar layanan aktif:")
    for data in layanan:
        if data["status"] == "Aktif":
            tampilkan_detail_layanan(data)

    pemohon = input("Nama pemohon/perusahaan: ").strip()
    kontak = input("Nomor telepon/email: ").strip()
    material = input("Jenis material: ").strip()
    id_layanan = input_angka("Pilih ID layanan: ")
    data_layanan = cari_data(layanan, id_layanan)

    if data_layanan is None:
        print("ID layanan tidak ditemukan.")
        return
    if data_layanan["status"] != "Aktif":
        print("Layanan tersebut sedang nonaktif.")
        return
    if pemohon == "" or kontak == "" or material == "":
        print("Semua data pemohon harus diisi.")
        return

    print("\nRingkasan pengajuan:")
    print("Pemohon:", pemohon)
    print("Kontak:", kontak)
    print("Material:", material)
    print("Layanan:", data_layanan["nama"])
    print("Harga: Rp", format(data_layanan["harga"], ","))
    yakin = input("Kirim pengajuan? (ya/tidak): ").strip().lower()

    if yakin == "ya":
        id_pengajuan = max([item["id"] for item in pengajuan], default=0) + 1
        data_baru = {
            "id": id_pengajuan,
            "pemohon": pemohon,
            "kontak": kontak,
            "material": material,
            "id_layanan": id_layanan,
            "nama_layanan": data_layanan["nama"],
            "status": "Menunggu"
        }
        pengajuan.append(data_baru)
        print("Pengajuan berhasil.")
        print("Nomor tracking:", data_baru["id"])
    else:
        print("Pengajuan dibatalkan.")

def tampilkan_pengajuan():
    print("\n--- DATA PENGAJUAN ---")
    if len(pengajuan) == 0:
        print("Belum ada pengajuan.")
    else:
        for data in pengajuan:
            print("ID:", data["id"], "| Pemohon:", data["pemohon"],
                  "| Kontak:", data["kontak"],
                  "| Material:", data["material"],
                  "| Layanan:", data["nama_layanan"],
                  "| Status:", data["status"])

def tracking_status():
    if len(pengajuan) == 0:
        print("Belum ada data pengajuan.")
        return

    tampilkan_pengajuan()
    id_data = input_angka("Masukkan nomor tracking: ")
    data = cari_data(pengajuan, id_data)

    if data is None:
        print("Pengajuan tidak ditemukan.")
        return

    print("Status saat ini:", data["status"])
    for nomor, status in enumerate(daftar_status, start=1):
        print(str(nomor) + ". " + status)

    pilihan = input_angka("Pilih status baru: ")
    if pilihan < 1 or pilihan > len(daftar_status):
        print("Pilihan tidak valid.")
        return

    status_baru = daftar_status[pilihan - 1]
    yakin = input("Ubah status menjadi " + status_baru + "? (ya/tidak): ").strip().lower()

    if yakin == "ya":
        data["status"] = status_baru
        print("Status berhasil diperbarui.")
    else:
        print("Perubahan dibatalkan.")

def rekapan_jenis_pengujian():
    print("==== REKAPAN BERDASARKAN JENIS PENGUJIAN ===")
    for data_layanan in layanan:
        jumlah = 0
        for data in pengajuan:
            if data["id_layanan"] == data_layanan["id"]:
                jumlah += 1
        print(data_layanan["nama"], ":", jumlah, "pengajuan")

def menu_utama():
    while True:
        print("===================================================")
        print("  SISTEM INFORMASI LAYANAN PENGAJUAN UJI PRODUK ")
        print("      METAL INDUSTRIES DEVELOPMENT CENTER")
        print("===================================================")
        print("1. Menampilkan / Mencari Data Pengujian")
        print("2. Menambahkan Data Pengujian")
        print("3. Mengubah Data Pengujian")
        print("4. Menghapus Data Pengujian")
        print("5. Cari Layanan berdasarkan Nama")
        print("6. Filter Kategori Pengujian")
        print("7. Pengajuan Layanan Pengujian")
        print("8. Tampilkan Data Pengajuan")
        print("9. Tracking / Update Status Pengujian")
        print("10. Rekapan Pengajuan per Layanan")
        print("---------------------------------------------------")
        print("11. Keluar Program")
        print("===================================================")

        pilihan = input("Selamat Datang di MIDC, Silakan pilih menu (1-11) : ").strip()

        if pilihan == "1":
            read_menu()
        elif pilihan == "2":
            create_menu()
        elif pilihan == "3":
            update_menu()
        elif pilihan == "4":
            delete_menu()
        elif pilihan == "5":
            cari_layanan()
        elif pilihan == "6":
            filter_kategori()
        elif pilihan == "7":
            ajukan_pengujian()
        elif pilihan == "8":
            tampilkan_pengajuan()
        elif pilihan == "9":
            tracking_status()
        elif pilihan == "10":
            rekapan_jenis_pengujian()
        elif pilihan == "11":
            print("Terima kasih telah menggunakan program MIDC.")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 1 sampai 11.")

        if pilihan != "11":
            input("Tekan Enter untuk kembali ke Menu Utama...")

try:
    menu_utama()
except KeyboardInterrupt:
    print("\nProgram diberhentikan.")
