# netsec-journey 
# netsec-journey

Repo ini catatan perjalanan 30 hari gua belajar network automation dan cybersecurity pakai Python. Tiap hari gua bikin satu proyek kecil atau catatan, biar konsisten dan kebentuk portofolio.

**Target:** network engineer + cybersecurity (minat: blockchain security)

## Struktur
- `week1/` : fondasi Python buat jaringan
- `week2/` : network automation
- `week3/` : security dasar
- `week4/` : blockchain security + portofolio
- `notes/` : catatan harian (TIL)


## Proyek yang sudah jadi

| Hari | Proyek | File |
|------|--------|------|
| D2 | Ping satu host (interaktif) | `week1/ping_host.py` |
| D3 | Subnet calculator CLI | `week1/subnet_calc.py` |
| D4 | Ping sweep satu subnet | `week1/ping_sweep.py` |
| D5 | Host checker dari file | `week1/host_checker.py` |

## Cara menjalankan
Butuh Python 3.10+ (tanpa library tambahan untuk minggu 1).

```
python week1/ping_host.py
python week1/subnet_calc.py
python week1/ping_sweep.py
python week1/host_checker.py
```

Ketik `q` untuk keluar dari program interaktif.

> Gunakan scanner hanya di jaringan milik sendiri atau yang sudah ada izinnya.

Catatan belajar per minggu ada di folder [`notes/`](notes/).
## Progress

### Minggu 1: Fondasi Python buat jaringan
- [x] D1: Setup Repo + README
- [x] D2: Hello Network: Ping Satu Host
- [x] D3: Subnet Calculator CLI
- [x] D4: Ping Sweep Satu Subnet
- [x] D5: Host Checker dari File
- [x] D6: Catatan Mingguan (TIL) + rapihin README
- [x] D7: Refactor + Bikin Fungsi Reusable

### Minggu 2: Network automation
- [ ] D8: Notif Telegram Kalau Host Mati
- [x] D9: Latency Logger ke CSV
- [ ] D10: Grafik Latency (matplotlib)
- [ ] D11: SSH Pertama Pakai Netmiko
- [ ] D12: Backup Config Router (satu device)
- [ ] D13: Backup Config Banyak Device + Timestamp
- [ ] D14: Rapihin Proyek Backup + Dokumentasi

### Minggu 3: Security dasar
- [ ] D15: Port Scanner Mini (socket)
- [ ] D16: Port Scanner Multi-Thread
- [ ] D17: Banner Grabbing
-