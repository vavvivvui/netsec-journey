import ipaddress
from concurrent.futures import ThreadPoolExecutor

from ping_host import ping


def sweep(cidr):
    net = ipaddress.ip_network(cidr, strict=False)
    if net.num_addresses > 1024:
        raise ValueError("Subnet kegedean, maksimal /22")
    hosts = [str(ip) for ip in net.hosts()]
    if not hosts:
        raise ValueError("Subnet ini nggak punya host yang bisa di-scan")
    with ThreadPoolExecutor(max_workers=50) as pool:
        hasil = list(pool.map(ping, hosts))
    return [h for h, hidup in zip(hosts, hasil) if hidup]


if __name__ == "__main__":
    print("Ping Sweep (ketik q buat keluar)")
    while True:
        cidr = input("\nMasukkan subnet (contoh 192.168.101.0/24): ").strip()
        if cidr.lower() in ("q", "quit", "exit"):
            print("Sampai jumpa!")
            break
        if not cidr:
            print("Subnet nggak boleh kosong.")
            continue
        try:
            aktif = sweep(cidr)
        except ValueError as e:
            print(f"Error: {e}")
            continue
        print(f"\nHost aktif: {len(aktif)}")
        for ip in aktif:
            print(" -", ip)