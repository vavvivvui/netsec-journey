import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from getpass import getpass
from pathlib import Path

from netmiko import NetmikoAuthenticationException, NetmikoTimeoutException

from backup_config import FOLDER_BACKUP, ambil_config, ambil_config_demo

FILE_DEVICES = Path(__file__).resolve().with_name("devices.json")


def backup_device(dev, password, folder, ambil):
    """Backup satu device. Return (nama, status, keterangan)."""
    nama = dev.get("name", dev["host"])
    params = {k: v for k, v in dev.items() if k != "name"}
    params["password"] = password
    try:
        teks = ambil(params)
    except NetmikoAuthenticationException:
        return nama, "GAGAL", "login ditolak"
    except NetmikoTimeoutException:
        return nama, "GAGAL", "timeout / SSH nggak terjangkau"
    except Exception as e:
        return nama, "GAGAL", type(e).__name__

    (folder / f"{nama}.txt").write_text(teks, encoding="utf-8")
    return nama, "OK", f"{len(teks.splitlines())} baris"


def main():
    if not FILE_DEVICES.exists():
        print("devices.json belum ada. Salin devices.example.json jadi devices.json lalu isi.")
        return

    demo = "--demo" in sys.argv
    ambil = ambil_config_demo if demo else ambil_config
    devices = json.loads(FILE_DEVICES.read_text(encoding="utf-8"))
    if demo:
        password = "demo"
        print("MODE DEMO: config palsu, nggak ada koneksi SSH beneran.\n")
    else:
        password = os.environ.get("DEVICE_PASSWORD") or getpass(
            "Password device (dipakai ke semua device): "
        )

    folder = FOLDER_BACKUP / datetime.now().strftime("%Y-%m-%d_%H%M%S")
    folder.mkdir(parents=True, exist_ok=True)
    print(f"Backup {len(devices)} device ke folder {folder.name} ...\n")

    with ThreadPoolExecutor(max_workers=5) as pool:
        hasil = list(pool.map(lambda d: backup_device(d, password, folder, ambil), devices))

    print(f"{'DEVICE':<22}{'STATUS':<9}KETERANGAN")
    print("-" * 55)
    for nama, status, ket in hasil:
        print(f"{nama:<22}{status:<9}{ket}")
    ok = sum(1 for _, status, _ in hasil if status == "OK")
    print(f"\nBerhasil {ok} dari {len(hasil)} device")


if __name__ == "__main__":
    main()