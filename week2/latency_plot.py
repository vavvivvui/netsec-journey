import csv
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

FILE_CSV = Path(__file__).resolve().with_name("latency_log.csv")
FILE_GAMBAR = Path(__file__).resolve().with_name("latency_chart.png")


def baca_csv(nama_file):
    """Return {host: {'waktu': [...], 'ms': [...], 'waktu_mati': [...]}}."""
    data = defaultdict(lambda: {"waktu": [], "ms": [], "waktu_mati": []})
    with open(nama_file, newline="", encoding="utf-8") as f:
        for baris in csv.DictReader(f):
            waktu = datetime.strptime(baris["waktu"], "%Y-%m-%d %H:%M:%S")
            d = data[baris["host"]]
            if baris["status"] == "MATI":
                d["waktu_mati"].append(waktu)
            elif baris["latency_ms"]:
                d["waktu"].append(waktu)
                d["ms"].append(float(baris["latency_ms"]))
    return data


def gambar(data):
    """Bikin grafik. Return figure, atau None kalau nggak ada data."""
    host_aktif = [h for h, d in data.items() if d["ms"]]
    selalu_mati = [h for h, d in data.items() if not d["ms"]]
    if not host_aktif:
        return None

    fig, ax = plt.subplots(figsize=(10, 5))
    ada_putus = False
    for host in host_aktif:
        d = data[host]
        ax.plot(d["waktu"], d["ms"], marker="o", markersize=3, linewidth=1.2, label=host)
        if d["waktu_mati"]:
            ax.scatter(
                d["waktu_mati"], [0] * len(d["waktu_mati"]),
                marker="x", color="red", zorder=3,
                label=None if ada_putus else "Tidak merespons",
            )
            ada_putus = True

    ax.set_title("Latency ke beberapa host")
    ax.set_xlabel("Waktu")
    ax.set_ylabel("Latency (ms)")
    ax.set_ylim(bottom=-5 if ada_putus else 0)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.autofmt_xdate()
    if selalu_mati:
        fig.text(0.01, 0.01, f"Selalu mati (tidak digambar): {', '.join(selalu_mati)}", fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    return fig


def main():
    nama_csv = Path(sys.argv[1]) if len(sys.argv) > 1 else FILE_CSV
    if not nama_csv.exists():
        print(f"File {nama_csv} nggak ketemu. Jalanin latency_logger.py dulu.")
        return

    fig = gambar(baca_csv(nama_csv))
    if fig is None:
        print("Belum ada data latency yang bisa digambar.")
        return

    fig.savefig(FILE_GAMBAR, dpi=150)
    print(f"Grafik disimpan ke {FILE_GAMBAR.name}")
    plt.show()  # jendela grafik, tutup dulu biar script selesai


if __name__ == "__main__":
    main()