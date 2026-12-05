from netutils import hosts_dari_subnet, minta_input, ping_banyak


def sweep(cidr):
    hasil = ping_banyak(hosts_dari_subnet(cidr), max_workers=50)
    return [host for host, hidup in hasil.items() if hidup]


if __name__ == "__main__":
    print("Ping Sweep (ketik q buat keluar)")
    while True:
        cidr = minta_input("\nMasukkan subnet (contoh 192.168.101.0/24): ")
        if cidr is None:
            print("Sampai jumpa!")
            break
        try:
            aktif = sweep(cidr)
        except ValueError as e:
            print(f"Error: {e}")
            continue
        print(f"\nHost aktif: {len(aktif)}")
        for ip in aktif:
            print(" -", ip)