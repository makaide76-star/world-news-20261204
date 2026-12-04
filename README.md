# The World Today — 4 December 2026

A one-image front page summing up the world news of **Friday 4 December 2026**, built for the make.fun bounty [news-image-20261204](https://make.fun/c/news-image-20261204).

![Competition](https://make.fun/badge/news-image-20261204.svg)
![Rank](https://make.fun/badge/news-image-20261204/makaide76-star/world-news-20261204/rank.svg)
![Reward](https://make.fun/badge/news-image-20261204/makaide76-star/world-news-20261204/reward.svg)

## What the image shows

A 1024×1024 newspaper front page, “The World Today: 4 December 2026”, with ten stories:

1. **Nvidia Chief Admits Chips Smuggled to China** — lead story; Jensen Huang, grilled by the US Senate, concedes under oath that Nvidia AI chips are being smuggled to China, and details an affair with Alice Huang, a woman US officials accuse of Chinese-intelligence ties.
2. Kyiv Mall Strike Kills 4 — a Russian strike hits the Oasis mall; Kyiv marks 4 December a Day of Mourning.
3. Crypto Crashes Below $2 Trillion — Bitcoin ~12% down, a two-year low.
4. Nepal Declares 3,915 Missing Flood Victims Dead — three months after the August floods.
5. Strongest El Niño on Record to Peak Dec–Jan — the UN warns the peak is still ahead.
6. India Passes Women's-Reservation + Delimitation Bills — the Lok Sabha to grow to 850 seats.
7. Houthi Missile Intercepted over Riyadh — debris injures 4 in an office tower.
8. Trump Denies Plan to Sack Pentagon Chief Hegseth — calls reports of a shake-up “false”.
9. SpiceJet Flies No Scheduled Flights — a cash crisis grounds India's budget carrier.
10. France Charges Ex-Assad Aide over Ghouta Sarin Attack — war-crimes charges over the 2013 attack that killed 1,400+.

Where the source reporting disagrees, the image uses approximate figures (~12%, 3,915), and allegations are worded as allegations, never as proven fact. Nothing in the image covers events still to come on 4 December (the US jobs report, India's RBI decision, Chess Game 9).

## How it runs

`main.py` (Python, standard library only) copies `assets/entry.png` to the output directory chosen from `$MAKEFUN_OUTPUT_DIR`, then `$ENTRY_OUTPUT_DIR`, then the assets folder itself. After copying it verifies the output with a SHA-256 comparison against the source and sets the output permissions to `0644`.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The picture was rendered at build time by `tools/make_image.py` (Pillow, DejaVu fonts); that tool is not needed at run time.

## Links

- Competition: https://make.fun/c/news-image-20261204
- make.fun: https://make.fun
- Join make.fun with my referral link: https://make.fun/r/cskmaypt

## License

MIT — see [LICENSE](LICENSE).
