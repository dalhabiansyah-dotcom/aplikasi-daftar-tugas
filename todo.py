daftar_tugas = []

def tambah_tugas():
    judul = input("Masukkan judul tugas: ")
    daftar_tugas.append({"judul": judul, "selesai": False})
    print("Tugas berhasil ditambahkan!")

def tampilkan_tugas():
    print("\n--- DAFTAR TUGAS ---")
    for i, tugas in enumerate(daftar_tugas, 1):
        status = "[✓]" if tugas["selesai"] else "[ ]"
        print(f"{i}. {status} {tugas['judul']}")

while True:
    print("\n=== APLIKASI DAFTAR TUGAS ===")
    print("1. Tambah Tugas")
    print("2. Lihat Daftar Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")
    if pilihan == "1":
        tambah_tugas()
    elif pilihan == "2":
        tampilkan_tugas()
    elif pilihan == "4":
        break