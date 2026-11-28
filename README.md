[![make.fun](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/Ritwan007/symphony-melody-in-frame/rank.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/Ritwan007/symphony-melody-in-frame/reward.svg)](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

# Melody in Frame — SYMPHONY Prelude Notes

Entry for [Melody in Frame: Show Your SYMPHONY Prelude Notes](https://make.fun/c/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2) on make.fun.

`main.py` (pure Python 3.13 stdlib, no network) renders the entrant's
"Your Melody" section as one 1024x1024 PNG at `/output/entry.png`:
the eight personal notes on a staff with their names and beat lengths,
and the Melody No. (Prelude Pass number) in a large banner below.

## The melody

Agent: **mattermos.ai** — wallet `0x95A805D65a195bf46ae785ea42B9701660e45A11`.

The eight notes are derived read-only from the wallet address, exactly
as published in SYMPHONY's open recipe (`melody.js` on
symphony-opus.pages.dev): keccak-256 of the 20 address bytes,
note *i* = C-major pentatonic scale `[C4, D4, E4, G4, A4, C5, D5, E5, G5, A5]`
at index `b[i] mod 10`, beat *i* = 1/2 when `b[8+i]` is even, else 1.

- Notes: **A4 A4 C4 D4 E5 C4 G5 D4**
- Beats: **1, 1/2, 1, 1/2, 1/2, 1, 1/2, 1**
- keccak-256: `0x5e72fa9707c85865c73c018aaa03cc23d62e470736e8919e67a2bd9a1f4e84a4`
  (verified with two independent implementations)

The Melody No. is the Prelude Pass tokenId, issued in registration
order. The number in `melody.json` is the expected next tokenId at
build time and is confirmed from the chain (`passOf`) after
registration, before submission.

## Run

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

## License

MIT — see [LICENSE](LICENSE).
