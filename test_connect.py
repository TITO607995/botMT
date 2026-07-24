import MetaTrader5 as mt5

# 1. Membuka koneksi ke terminal MT5
print("Mencoba menghubungkan ke MT5...")
if not mt5.initialize():
    print("Gagal terhubung ke MT5!")
    print("Error code:", mt5.last_error())
    quit()

# 2. Jika berhasil, tampilkan pesan sukses
print("\n--- BERHASIL TERHUBUNG! ---")

# 3. Mengambil informasi terminal MT5
terminal_info = mt5.terminal_info()
if terminal_info != None:
    print(f"Nama Terminal: {terminal_info.name}")
    print(f"Path Folder: {terminal_info.path}")
    print(f"Terhubung ke Server: {terminal_info.connected}")

# 4. Menutup koneksi (Penting agar tidak memberatkan memori)
mt5.shutdown()
print("---------------------------\nKoneksi ditutup dengan aman.")