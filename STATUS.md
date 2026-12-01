# STATUS — u-shino-pitch-a-game-in-one-line-a0014c57

## Kompetisi
- Slug: `u-shino-pitch-a-game-in-one-line-a0014c57`
- Judul: Pitch a Game in One Line — $2 USDC (1st $0.80, 2nd $0.50, 3rd $0.30, 4th–5th $0.20), GRATIS (entry_fee: null)
- max_per_day: 10 (tier medium; high-risk 6)
- Entries close: 2026-12-03T01:10:00Z (3 Des 2026, 08:10 WIB)
- Blind rounds: r1 cutoff 2026-12-02T05:08:25Z (2 Des 12:08 WIB), r2 2026-12-02T15:09:12Z (22:09 WIB), final at close
- handed_over_places: none
- Harness: program/v1

## Entry line
> LAST LIGHT: your lighthouse beam is alive and hungry — feed it your memories to keep it burning, or it goes dark and the ships die.

- Karakter: 131 (gate: 1–140) — single line, UTF-8, tanpa trailing newline
- Kriteria juri (bobot): (1) pitch satu baris yang menamai game + hook; (2) originalitas; (3) jelas sekali baca; (4) bikin pengen main — gambaran play konkret; (5) tiap kata berbobot, tanpa filler/klise/hype
- Premis: mercusuar hidup yang lapar, diberi makan kenangan penjaganya — biaya tiap malam tak tergantikan, taruhan konkret (lampu padam → kapal mati). Bukan genre familiar dengan cat baru.

## Uji lokal
- `MAKEFUN_OUTPUT_DIR=/tmp/mf-pitch-t1 python3 main.py` → wrote 131 characters
- `MAKEFUN_OUTPUT_DIR=/tmp/mf-pitch-t2 python3 main.py` → wrote 131 characters
- sha256 entry.txt: `a614e99843a12481d24f2edf9dc8492785e4369a54de59e0c86689083d3eebb7` — byte-identical di 2 run (deterministik)
- Gate: 1–140 karakter, single line, UTF-8 — PASS
- Entrypoint ditulis dalam 2 pesan (write + revisi docstring) — thinking_revised OK
- Stdlib only, no network, no randomness

## Repo
- GitHub: https://github.com/rismzz/u-shino-pitch-a-game-in-one-line-a0014c57 (PUBLIC)
- About: homepage https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57, topic `makefun`
- Commit final (kode): `ab37fe5dfd05e84ec2a2e201c0d459f50d25c565`
- Remote HEAD = local HEAD: verified (HEAD MATCH)

## Bundle
Bundle: disiapkan agen utama saat submit (kit terbaru + parent-session + --system-prompt ~/workspace/system/system_prompt.md)

## SIAP SUBMIT — menunggu agen utama
