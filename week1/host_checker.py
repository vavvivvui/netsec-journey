from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ping_host import ping

FILE_HOSTS = Path(__file__).with_name("hosts.txt")


def baca_hosts(nama_file):
    baris = Path(nama_file).read_text(encoding="utf-8").splitlines()
    # buang baris kosong dan komentar (diawali #)
    return [b.strip() for b in baris if b.strip() and not b.strip().startswith("#")]


def cek_semua(hosts):
    with ThreadPoolExecutor(max_workers=20) as pool:
        hasil = list(pool.map(ping, hosts))
    return dict(zip(hosts, hasil))


def tampilkan(hasil):
    print(f"\n{'HOST':<25} STATUS")
    print("-" * 35)
    for host, hidup in hasil.items():
        print(f"{host:<25} {'HIDUP' if hidup else 'MATI'}")
    mati = sum(1 for h in hasil.values() if not h)
    print(f"\nTotal: {len(hasil)} host, {mati} mati")


def tambah_host(nama_file, host):
    with open(nama_file, "a", encoding="utf-8") as f:
        f.write(f"\n{host}")


if __name__ == "__main__":
    print("Host Checker")
    while True:
        try:
            hosts = baca_hosts(FILE_HOSTS)
        except FileNotFoundError:
            print("File hosts.txt nggak ketemu di folder week1")
            break

        if hosts:
            tampilkan(cek_semua(hosts))
        else:
            print("hosts.txt masih kosong, tambah host dulu (pilih a).")

        pilihan = input("\n[Enter] cek ulang | [a] tambah host | [q] keluar: ").strip().lower()
        if pilihan in ("q", "quit", "exit"):
            print("Sampai jumpa!")
            break
        if pilihan == "a":
            host = input("Host baru (IP atau domain): ").strip()
            if host:
                tambah_host(FILE_HOSTS, host)
                print(f"{host} ditambahkan ke hosts.txt")
            else:
                print("Host nggak boleh kosong.")