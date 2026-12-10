# Changelog

## v0.1.0
### Ditambahkan
- Struktur monorepo, `.gitignore`, `.gitattributes` (Git LFS untuk STL/DAE/STEP)
- Kelas PID dasar, simulasi respon step motor
- Anti-windup (conditional integration) dan saturasi keluaran PID
- Unit test (5 kasus) dan workflow CI GitHub Actions
### Diperbaiki
- PID menolak `dt <= 0` (mencegah pembagian nol)
