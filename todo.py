daftar_tugas = []

def tambah_tugas():
    judul = input("Masukkan judul tugas: ").strip()
    # Fitur validasi agar judul tidak kosong
    if not judul:
        print("Error: Judul tugas tidak boleh kosong!")
        return
    daftar_tugas.append({"judul": judul, "selesai": False})
    print("Tugas berhasil ditambahkan!")

def tandai_selesai():
    if not daftar_tugas:
        print("Belum ada tugas.")
        return

    # Tampilkan daftar sederhana dulu agar tahu nomornya
    print("\n--- DAFTAR TUGAS ---")
    for i, tugas in enumerate(daftar_tugas, 1):
        status = "[✓]" if tugas["selesai"] else "[ ]"
        print(f"{i}. {status} {tugas['judul']}")

    try:
        nomor = int(input("Masukkan nomor tugas yang selesai: "))
        if 1 <= nomor <= len(daftar_tugas):
            daftar_tugas[nomor - 1]["selesai"] = True
            print("Tugas ditandai selesai!")
        else:
            print("Nomor tugas tidak valid.")
    except ValueError:
        print("Masukkan angka yang benar!")

while True:
    print("\n=== APLIKASI DAFTAR TUGAS ===")
    print("1. Tambah Tugas")
    print("2. Lihat Daftar Tugas (Kosong di branch B)")
    print("3. Tandai Tugas Selesai")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")
    if pilihan == "1":
        tambah_tugas()
    elif pilihan == "3":
        tandai_selesai()
    elif pilihan == "4":
        break