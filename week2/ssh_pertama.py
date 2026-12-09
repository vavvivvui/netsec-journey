from getpass import getpass

from netmiko import ConnectHandler, NetmikoAuthenticationException, NetmikoTimeoutException

# perintah info dasar untuk tiap jenis device
PERINTAH_INFO = {
    "cisco_ios": "show version",
    "cisco_xe": "show version",
    "mikrotik_routeros": "/system resource print",
}


def main():
    print("SSH Pertama pakai Netmiko")
    host = input("Host/IP: ").strip()
    tipe = input("Tipe device [cisco_ios / mikrotik_routeros] (Enter = cisco_ios): ").strip() or "cisco_ios"
    user = input("Username: ").strip()
    password = getpass("Password (nggak kelihatan pas diketik): ")

    device = {"device_type": tipe, "host": host, "username": user, "password": password}

    print(f"\nMenghubungi {host} ...")
    try:
        with ConnectHandler(**device) as koneksi:
            print("Terhubung! Prompt device:", koneksi.find_prompt())
            perintah = PERINTAH_INFO.get(tipe, "show version")
            print(f"\n> {perintah}\n")
            print(koneksi.send_command(perintah))
    except NetmikoAuthenticationException:
        print("Login gagal: cek username dan password.")
    except NetmikoTimeoutException:
        print(f"Timeout: {host} nggak bisa dihubungi lewat SSH. Cek IP, SSH aktif, dan firewall.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()