import csv
import sys
import time
from datetime import datetime
from pathlib import Path

# supaya bisa import netutils dari folder week1
RAIZ = Path(__file__).resolve().parent.parent
sys.path.append(str(RAIZ / "week1"))
from netutils import baca_daftar, ping_detail_banyak  # noqa: E402

FILE_HOSTS = RAIZ / "week1" / "hosts.txt"
FILE_CSV = Path(__file__).resolve().with_name("latency_log.csv")
INTERVAL_DETIK = 10
KOLOM = ["waktu", "host", "status", "latency_ms"]


def tulis_baris(nama_file, baris):
    """Tambah baris ke CSV. Bikin header kalau file masih baru."""
    baru = not nama_file.exists() or nama_file.stat().st_size == 0
    with open(nama_file, "a", newline="", encoding="utf-8") as f:
        penulis = csv.writer(f)
        if baru:
            penulis.writerow(KOLOM)
        penulis.writerows(baris)


def catat_sekali(hosts):
    """Ping semua host sekali, simpan ke CSV, return hasilnya."""
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    hasil = ping_detail_banyak(hosts)
    baris = [
        [waktu, host, "HIDUP" if hidup else "MATI", "" if ms is None else ms]
        for host, (hidup, ms) in hasil.items()
    ]
    tulis_baris(FILE_CSV, baris)
    return hasil


def ringkas(nama_file):
    """Baca CSV, tampilkan statistik per host."""
    data = {}
    with open(nama_file, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = data.setdefault(r["host"], {"total": 0, "mati": 0, "ms": []})
            d["total"] += 1
            if r["status"] == "MATI":
                d["mati"] += 1
            elif r["latency_ms"]:
                d["ms"].append(float(r["latency_ms"]))

    print(f"{'HOST':<20}{'SAMPEL':>7}{'LOSS%':>8}{'RATA2':>9}{'MIN':>8}{'MAX':>8}")
    print("-" * 60)
    for host, d in data.items():
        loss = d["mati"] / d["total"] * 100
        if d["ms"]:
            rata = sum(d["ms"]) / len(d["ms"])
            baris = f"{rata:>9.1f}{min(d['ms']):>8.1f}{max(d['ms']):>8.1f}"
        else:
            baris = f"{'-':>9}{'-':>8}{'-':>8}"
        print(f"{host:<20}{d['total']:>7}{loss:>8.1f}{baris}")
    print("\nSatuan latency: ms")


def main():
    print(f"Logger jalan, catat tiap {INTERVAL_DETIK} detik ke {FILE_CSV.name}")
    print("Tekan Ctrl+C buat berhenti dan lihat ringkasan.\n")
    try:
        while True:
            hosts = baca_daftar(FILE_HOSTS)
            hasil = catat_sekali(hosts)
            mati = sum(1 for hidup, _ in hasil.values() if not hidup)
            print(f"[{time.strftime('%H:%M:%S')}] {len(hosts)} host dicatat, {mati} mati")
            time.sleep(INTERVAL_DETIK)
    except KeyboardInterrupt:
        print("\nLogger dihentikan.\n")

    if FILE_CSV.exists():
        ringkas(FILE_CSV)


if __name__ == "__main__":
    main()