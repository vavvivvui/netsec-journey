import platform
import subprocess


def ping(host):
    windows = platform.system().lower() == "windows"
    cmd = ["ping", "-n" if windows else "-c", "1", host]
    if windows:
        cmd += ["-w", "1000"]  # timeout 1000 ms
    else:
        cmd += ["-W", "1"]     # timeout 1 detik
    hasil = subprocess.run(cmd, capture_output=True, text=True)
    return "TTL=" in hasil.stdout.upper()


if __name__ == "__main__":
    print("Ping Checker (ketik q buat keluar)")
    while True:
        host = input("\nMasukkan host/IP: ").strip()
        if host.lower() in ("q", "quit", "exit"):
            print("Sampai jumpa!")
            break
        if not host:
            print("Host nggak boleh kosong.")
            continue
        if ping(host):
            print(f"{host} HIDUP")
        else:
            print(f"{host} MATI / tidak merespons")