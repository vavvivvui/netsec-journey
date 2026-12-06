"""Fungsi bantu jaringan yang dipakai ulang di banyak program."""
import ipaddress
import platform
import re 
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

KATA_KELUAR = ("q", "quit", "exit")


POLA_WAKTU = re.compile(r"(?:time|waktu)\s*([=<])\s*([\d.]+)\s*ms", re.IGNORECASE)


def _jalankan_ping(host, timeout_ms=1000):
    """Jalanin ping sekali, return teks output-nya."""
    if platform.system().lower() == "windows":
        cmd = ["ping", "-n", "1", "-w", str(timeout_ms), host]
    else:
        cmd = ["ping", "-c", "1", "-W", str(max(1, timeout_ms // 1000)), host]
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def ping(host, timeout_ms=1000):
    """Return True kalau host membalas ping."""
    return "TTL=" in _jalankan_ping(host, timeout_ms).upper()


def ping_detail(host, timeout_ms=1000):
    """Return (hidup, latency_ms). latency_ms = None kalau mati atau nggak kebaca."""
    teks = _jalankan_ping(host, timeout_ms)
    hidup = "TTL=" in teks.upper()
    ms = None
    if hidup:
        cocok = POLA_WAKTU.search(teks)
        if cocok:
            ms = float(cocok.group(2))
    return hidup, ms


def ping_detail_banyak(hosts, max_workers=20):
    """Ping banyak host barengan. Return dict {host: (hidup, latency_ms)}."""
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        hasil = list(pool.map(ping_detail, hosts))
    return dict(zip(hosts, hasil))


def ping_banyak(hosts, max_workers=20):
    """Ping banyak host barengan. Return dict {host: True/False}."""
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        hasil = list(pool.map(ping, hosts))
    return dict(zip(hosts, hasil))


def hosts_dari_subnet(cidr, batas=1024):
    """Ubah '192.168.1.0/24' jadi daftar IP host. Raise ValueError kalau salah."""
    net = ipaddress.ip_network(cidr, strict=False)
    if net.num_addresses > batas:
        raise ValueError("Subnet kegedean, maksimal /22")
    hosts = [str(ip) for ip in net.hosts()]
    if not hosts:
        raise ValueError("Subnet ini nggak punya host yang bisa di-scan")
    return hosts


def baca_daftar(nama_file):
    """Baca file teks, buang baris kosong dan komentar (diawali #)."""
    baris = Path(nama_file).read_text(encoding="utf-8").splitlines()
    return [b.strip() for b in baris if b.strip() and not b.strip().startswith("#")]


def minta_input(pesan):
    """Tanya terus sampai ada isi. Return None kalau user ngetik q."""
    while True:
        teks = input(pesan).strip()
        if teks.lower() in KATA_KELUAR:
            return None
        if teks:
            return teks
        print("Input nggak boleh kosong.")