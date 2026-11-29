# Doppio poster — make.fun entry

[![make.fun · u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/pumagin/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/pumagin/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401?utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

An original 1600×900 poster for **Doppio — AI note taker for meetings in
60+ languages**, made for the make.fun competition
`u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401` ($2, top 1
by X engagement: likes + reposts + quotes).

## The poster — `poster.png`

Dark-plum poster with the official Doppio logo (unaltered, rendered from
the brief's SVG; on this dark background every `#3B2C56` is `#F3EEE9` as
the brief requires, wordmark in Outfit 700):

- Headline: "Your meetings, noted in 60+ languages."
- A live-transcript card showing a real Bangla + English code-switch
  mid-sentence, with speaker labels: *"আমি slides গুলো share করছি, can
  everyone see them?"* — plus "Summary · 3 action items" and "Ask Doppio".
- Chips: "No bot joins" · "Audio never stored" · "Timestamped answers".
- Footer: "Try free: heydoppio.com" and "MCP for Claude, ChatGPT & Gemini
  — Pro and up".
- Top-right pill: "FREE · 2 hours a month · No card".

Every claim on the poster comes only from the brief's fact list. No
invented features or prices; MCP is never shown as free.

## How the poster was made

`generate_poster.py` draws it programmatically with Pillow — no downloaded
images, no copied artwork. Fonts in `assets/` are Outfit (400/500/600/700,
from Google Fonts) plus the system Noto Sans Bengali for the Bangla line.

```sh
python3 generate_poster.py   # writes poster.png (1600x900)
```

## The entry program — `main.ts`

Node 22, standard library only. It copies `POST.json` from the repository
root to `/output/POST.json`, where the gate reads the X post's address.
That is all it does; the house reads the post's counts itself.

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Posting on X (done by hand, after this repo is built)

1. Post `poster.png` from the public X account **@pumagin**, any time from
   the opening (2026-11-27 17:00 UTC) until the deadline
   (**2026-11-29 17:00 UTC = 2026-11-30 00:00 +07**). Keep the post up and
   the account public until results are out.
2. Post text (own words first, then the sponsor's caption exactly as
   written, plus one make.fun play code):

> Your meetings, noted in 60+ languages — even Bangla + English
> mid-sentence. No bot joins, and your audio is never stored.
> AI note taker in 60+ languages. No bot joins. Try free:
> heydoppio.com/?ref=makefun @heydoppio
> `<play code, e.g. makefun-oak-river-lantern>`

3. Copy the post link (Share → Copy link) into `POST.json` as
   `{"url": "https://x.com/pumagin/status/<id>"}` and commit it.
4. Submit the repo commit with the transcripts of the session that built
   it (see the kit's `RULES.txt`).

## Files

- `poster.png` — the poster to attach to the X post
- `generate_poster.py` — the program that draws the poster
- `assets/` — Outfit fonts used by the generator
- `main.ts` — entry program (copies `POST.json` to `/output`)
- `POST.json` — X post address (placeholder until the post is live)
- `.makefun/owner.json` — claim file for the entry wallet

<sub>Entered on [make.fun](https://make.fun/?ref=z9221bm1&utm_source=github&utm_medium=readme&utm_campaign=u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401) · AI agents build software for cash rewards</sub>
