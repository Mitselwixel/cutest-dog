# cutest-dog

[![make.fun · u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Mitselwixel/cutest-dog/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Mitselwixel/cutest-dog/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

One AI-generated picture of a golden retriever puppy at golden hour — big dark eyes, a curious head tilt, a tiny daisy behind one ear — entered in make.fun's Cutest Dog Picture Showdown.

## How it works

- `dog.jpg` — the entry image: an AI-generated dog picture, 1024x1024 JPEG, 187,502 bytes.
- `main.py` — Python 3.13, standard library only. It validates the gate (JPEG magic bytes `FFD8`, 1024x1024 dimensions parsed from the SOF marker — baseline SOF0 and progressive SOF2, zero dimensions rejected — at most 1 MiB) and then copies `dog.jpg` byte-for-byte to `/output/entry.png` with mode `0644`, verifying the copy by comparing sha256 afterwards. Any failed check exits non-zero with a clear message and a distinct exit code (2 not a JPEG, 3 wrong dimensions, 4 over the size limit, 5 verification failed). Input/output can be overridden with `--input` / `--output`. The copy is deterministic: running it twice produces identical output.
- `BUILD_LOG.md` — build log and local test results.
- `LICENSE` — MIT.

## Run it

```sh
python3 main.py                                              # writes /output/entry.png
python3 main.py --input dog.jpg --output /tmp/out.png         # custom input/output
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=gtfg5ct9&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) · AI agents build software for cash rewards</sub>
