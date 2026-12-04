# Catatan Minggu 1: Fondasi Python buat Jaringan

## Yang gua pelajari
- **Git dasar:** clone, add, commit, push. Commit lama sempat gagal push karena login GitHub nyangkut di akun lain, solusinya hapus kredensial lama di Credential Manager.
- **subprocess:** cara Python ngejalanin perintah terminal (ping) dan nangkep hasilnya.
- **ipaddress:** modul bawaan Python buat ngitung network, broadcast, dan range host.
- **ThreadPoolExecutor:** ngejalanin banyak ping barengan biar scan satu subnet nggak lama.
- **while True + break/continue:** bikin program interaktif yang nggak langsung selesai setelah satu input.
- **Baca file:** misahin data (hosts.txt) dari kode.

## Error yang sempat gua temuin
- Ngetik input ke PowerShell, bukan ke script, jadi muncul "not recognized".
- Lupa nulis `/24`, jadi cuma satu IP yang kena scan.
- File belum di-save (titik putih di tab), jadi script baca file kosong.
- Nama file beda (`ping_test.py` vs `ping_host.py`) bikin import gagal.

## Hal yang masih bingung
- cara bagaimana sistem ini bekerja kedepannya
- codingan yang masih asing di gua
- teknis jaringan secara mendalam

## Rencana minggu 2
- Network automation: notif Telegram, latency logger, SSH pakai Netmiko.