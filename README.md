# COAL-OS

Agent audit garapan **$0** untuk **Fly.io Hack-mas 2026** (solo: Ijo Lumut / lumuti118).

Sebelum gas garapan/hackathon apa pun, COAL-OS cek gate keras:

- **Fee** > $0 -> SKIP
- **Kartu kredit/debit wajib** -> SKIP (opsional -> CONDITIONAL, jangan ditambah)
- **KYC muka/selfie** -> SKIP (ID saja -> CONDITIONAL)
- **Deadline** lewat / buffer < 2x estimasi kerja -> SKIP / CONDITIONAL

Verdict: **LAYAK / CONDITIONAL / SKIP**, lengkap dengan alasan per gate.
Aturan main: stop bila kartu/fee. Cek 3x sebelum submit final, jangan submit tanpa bukti.

## Demo

- Publik: https://lumuti118.github.io/coal-os/
- Sprite: `coal-os` (org `ijo-lumut2`), connector: **GitHub** (lumuti118, OAuth)
- Sprite URL: https://http--coal-os--default--ijo-lumut2.sprites.app

## Jalan di Sprite (flyctl)

```bash
fly sprites exec -o ijo-lumut2 -s coal-os -- bash -lc "git clone https://github.com/lumuti118/coal-os.git /home/sprite/coal-os 2>/dev/null || git -C /home/sprite/coal-os pull"
fly sprites services register -o ijo-lumut2 -s coal-os http --port 8080 -- python3 /home/sprite/coal-os/app.py
fly sprites config update -o ijo-lumut2 coal-os --url-auth public
```

Lokal: `python3 app.py` lalu buka http://localhost:8080 (`/healthz` = ok).
Stdlib only, $0, tanpa kartu, tanpa KYC muka. Spend limit Sprite dipasang $1 (welcome credit).

## Hack-mas checklist

- [x] Rules resmi dicek: fly.io/hackmas (agent di Sprite + >=1 connector, repo publik, demo publik, post sosial tag @flydotio)
- [x] Akun Fly Free $0, $1 welcome credit, tanpa kartu
- [x] Sprite coal-os + GitHub connector terhubung
- [x] Repo publik ini
- [ ] Demo Sprite publik terverifikasi (url-auth public + service jalan)
- [ ] Post X @liki778 tag @flydotio (draft siap, belum publish)
- [ ] Submit form sebelum tengah malam PST 1 Jan 2027 = 2 Jan 15:00 WIB (target aman 1 Jan 15:00 WIB, keras 2 Jan 14:59 WIB) - hanya setelah cek 3x bukti
