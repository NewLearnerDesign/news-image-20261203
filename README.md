# Sum up 3 December's world news in one image

make.fun bounty: https://make.fun/bounty/news-image-20261203
Deadline: Saturday 5 December 2026, 12:00 UTC (07:00 WIB).
Prize: $100 total, 50 places paid (1st $20).

## What it is

A 1024x1024 poster, `entry.png` (122 KB, under the 1 MiB limit),
summarising Thursday 3 December 2026 in 6 stories:

1. Kyiv under fire — Russian strike on a shopping centre, at least 4 killed
2. Strait of Hormuz — oil tanker explodes after hitting a sea mine
3. Nepal — 3,915 missing after August floods declared dead
4. Washington — Senate passes Epstein Files Transparency Act II unanimously
5. Tech — Nvidia chief Jensen Huang testifies before Senate on China chips
6. Climate — November about 2.05°C above pre-industrial, a monthly record

Sources checked 4 Dec 2026 (WIB): Just Security Early Edition 3 Dec 2026,
Reuters/AP via WP/NEWS morning & evening 3 Dec, OpenChronicle global brief 3 Dec.

## How the program works

`main.py` is stdlib-only, no network. It copies the poster held in this
repository to `/output/entry.png` (mode 0644), as the brief allows
("the simplest program copies an image the repository holds").
Run it twice and both runs write identical bytes.

Run locally: `python3 main.py` (writes /output/entry.png)

## Still needed to submit (not done here)

- A make.fun account + Solana wallet for payout (user decision — the
  browser sign-in failed on 4 Dec 07:38 WIB and no account/wallet was created)
- A public GitHub repo owned by the user, created after the competition
  opened, with these files at its root under an OSI licence (MIT included)
- AI coding-agent transcripts of the sessions that built it, bundled with
  the submission (per make.fun skill.md)
