# One Emoji for Your Wallet Today
[![make.fun · u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/khaliefk/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/khaliefk/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

See the bounty page at https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.


Entry for the make.fun bounty `u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9`.

The entry is 🫠

That is the wallet today. A meltdown in progress. Liquidated, sliding, still holding a smile together while the balance turns to soup. Traders read it in half a second, which is the whole point of a mood signal.

One emoji. Nothing else in the file. The character is a single codepoint, U+1FAE0, so there is no joiner sequence or variation selector hiding a second glyph in the bytes.

## Run it

```
python3 main.py
```

The program writes the emoji to `/output/entry.txt`. On a machine where that path cannot be created, it falls back to `./entry.txt` in the working directory. After writing, it reads the file back and checks the content matches the emoji exactly. A mismatch raises an assertion instead of shipping a bad entry.

Output looks like this:

```
🫠 (U+1FAE0, 1 chars) -> /output/entry.txt
```

## Files

- `main.py` holds the entry and the write logic.
- `LICENSE` is MIT.
