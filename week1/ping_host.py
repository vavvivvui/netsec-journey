from netutils import minta_input, ping

if __name__ == "__main__":
    print("Ping Checker (ketik q buat keluar)")
    while True:
        host = minta_input("\nMasukkan host/IP: ")
        if host is None:
            print("Sampai jumpa!")
            break
        print(f"{host} {'HIDUP' if ping(host) else 'MATI / tidak merespons'}")