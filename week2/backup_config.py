import sys
from datetime import datetime
from getpass import getpass
from pathlib import Path

from netmiko import ConnectHandler, NetmikoAuthenticationException, NetmikoTimeoutException

FOLDER_BACKUP = Path(__file__).resolve().parent / "backups"

# perintah ambil config untuk tiap jenis device
PERINTAH_BACKUP = {
    "cisco_ios": "show running-config",
    "cisco_xe": "show running-config",
    "mikrotik_routeros": "/export",
}


def ambil_config(device):
    """Konek via SSH ke device, return teks konfigurasinya."""
    perintah = PERINTAH_BACKUP.get(device["device_type"], "show running-config")
    with ConnectHandler(**device) as koneksi:
        if device.get("secret"):
            koneksi.enable()
        return koneksi.send_command(perintah, read_timeout=60)


def ambil_config_demo(device):
    """Pura-pura jadi device supaya bisa tes tanpa hardware."""
    host = device["host"]
    return (
        "! CONFIG DEMO (bukan device asli)\n"
        f"hostname demo-{host}\n"
        "interface GigabitEthernet0/0\n"
        f" ip address {host} 255.255.255.0\n"
        "!\n"
        "end\n"
    )


def simpan_backup(host, teks, folder=FOLDER_BACKUP):
    """Simpan teks config ke file bernama host + timestamp. Return path file."""
    folder.mkdir(parents=True, exist_ok=True)
    stempel = datetime.now().strftime("%Y%m%d-%H%M%S")
    jalur = folder / f"{host.replace(':', '_')}_{stempel}.txt"
    jalur.write_text(teks, encoding="utf-8")
    return jalur


def main():
    demo = "--demo" in sys.argv
    print("Backup Config Router (satu device)" + (" [MODE DEMO]" if demo else ""))
    host = input("Host/IP: ").strip()
    tipe = input("Tipe device [cisco_ios / mikrotik_routeros] (Enter = cisco_ios): ").strip() or "cisco_ios"
    user = input("Username: ").strip()
    password = getpass("Password (nggak kelihatan pas diketik): ")
    secret = getpass("Enable secret (Enter kalau nggak ada): ")

    device = {"device_type": tipe, "host": host, "username": user, "password": password}
    if secret:
        device["secret"] = secret

    ambil = ambil_config_demo if demo else ambil_config
    print(f"\nMenghubungi {host} ...")
    try:
        teks = ambil(device)
    except NetmikoAuthenticationException:
        print("Login gagal: cek username dan password.")
        return
    except NetmikoTimeoutException:
        print(f"Timeout: {host} nggak bisa dihubungi lewat SSH. Cek IP, SSH aktif, dan firewall.")
        return
    except Exception as e:
        print(f"Error: {e}")
        return

    jalur = simpan_backup(host, teks)
    print(f"Backup tersimpan: {jalur} ({len(teks.splitlines())} baris)")


if __name__ == "__main__":
    main()