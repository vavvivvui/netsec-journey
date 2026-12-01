import ipaddress

def hitung_subnet(cidr):
    net = ipaddress.ip_network(cidr, strict=False)
    total = net.num_addresses
    usable = max(total - 2, 0)  # dikurangi network & broadcast
    return {
        "Network": str(net.network_address),
        "Netmask": str(net.netmask),
        "Wildcard": str(net.hostmask),
        "Broadcast": str(net.broadcast_address),
        "Host pertama": str(net.network_address + 1),
        "Host terakhir": str(net.broadcast_address - 1),
        "Jumlah host": usable,
    }

if __name__ == "__main__":
    cidr = input("Masukkan IP/prefix (contoh 192.168.1.10/24): ")
    try:
        hasil = hitung_subnet(cidr)
        for nama, nilai in hasil.items():
            print(f"{nama:<14}: {nilai}")
    except ValueError:
        print("Format salah. Contoh yang bener: 192.168.1.10/24")