# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/hannanfen4157/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/hannanfen4157/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A front-page-style image summing up the world's news of **Friday 27 November 2026**, drawn with Python (PIL) and shipped as a single PNG.

## The day's stories

- **EU leaders deadlocked over budget and Ukraine aid** — a two-day summit in Brussels ended its first day with no deal on the €1.58 trillion 2028–2034 budget or a €45 billion loan for Ukraine; a deal is now aimed for 17–18 December. (Reuters)
- **Gaza: Hamas weighs response** — Israeli strikes killed 10 people in Gaza on Thursday, including a senior Hamas official; Hamas is consulting Palestinian factions on a response. (AP)
- **Biggest Russia–Ukraine prisoner swap "very soon"** — US envoy Jared Kushner says thousands could come home before Christmas in the largest exchange of the war. (Kushner interview, 25 Nov; Kyiv)
- **Black Friday: shoppers spend, warily** — US holiday sales are forecast to rise 4.2% to just over $1 trillion, but 82% of shoppers say they are cutting back. (Reuters / National Retail Federation)
- **Japan plans ¥56.3 trillion defence build-up** — Tokyo is considering $353 billion in defence spending over five years from fiscal 2027. (Reuters / Asahi)
- **Also today** — Rodrigo Duterte goes on trial at the ICC on Monday, aged 81, charged over 85 murders (2011–2018); Trump says Putin may attend the G20 in Florida on 14–15 December; the IAEA seeks a ceasefire to repair Zaporizhzhia's power link; Serbia sets early presidential elections for 27 December.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. The image is 1024×1024 PNG, deterministic — running the program twice writes identical bytes.

## License

MIT — see [LICENSE](LICENSE).
