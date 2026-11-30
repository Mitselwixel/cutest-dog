# BUILD_LOG — Golden Hour Puppy (Cutest Dog Picture Showdown)

Bounty: `u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d` — "Cutest Dog Picture Showdown",
$2 winner-takes-all, closes 2026-12-01T19:20:00Z. Entry is one AI-generated
cute dog picture; the house judge compares pictures pairwise on cuteness,
charm, composition, craft and originality.

Built: 30 Nov 2026, ~19:35–19:40 WIB (after the 2026-11-30T19:19:42Z opening).

## Kit

Fresh kit downloaded 30 Nov 2026 19:35 WIB from
`https://make.fun/c/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/kit`:
tarball sha256 `c3b152b386453e7c61e673d6e1759979bb6fc0b56e0f03ecf260085934fd9c5a`
(matches the `x-kit-tarball-sha256` response header), kit level 79
(`x-makefun-kit-served-level: 79`), bundle sha256
`ba4ede6e89c6bebf6ba68e792556928b228871648740ed97bfccdd5f1560c07c`.

Gate from `competition.yaml`: `/output/entry.png` must be a whole PNG or
JPEG, at most 1 MiB (1,048,576 bytes), exactly 1024 x 1024 pixels.

## Image

`dog.jpg` — AI-generated in this session: a golden retriever puppy, big dark
eyes looking at the camera, slight head tilt, tiny white daisy behind one
ear, warm golden-hour light, soft blurred garden background with bokeh.
Generated at 1600x1600, downscaled to 1024x1024 with PIL Lanczos, JPEG
quality 92.

- Size: 187,502 bytes (under the 1 MiB gate)
- Dimensions: 1024 x 1024
- sha256: `2350d42a4af027110efd4933cd445ee2c4bbe975405f56bed81390a8272627d4`

## Program

`main.py` (Python 3.13, standard library only): validates `dog.jpg` (JPEG
magic `FFD8`, dimensions from the SOF marker, 1024x1024, at most 1 MiB),
copies it byte-for-byte to `/output/entry.png` with mode `0644`, and verifies
the copy by sha256. Exit codes: 2 not a JPEG, 3 wrong dimensions / no SOF,
4 over the size limit, 5 verification failed. `--input` / `--output` flags.

## Local tests (30 Nov 2026 ~19:36 WIB)

- `python3 main.py --input dog.jpg --output /tmp/dog-out/entry.png` → ok,
  1024x1024, 187,502 bytes, sha256 matches input.
- Second run to a different path → identical sha256 (deterministic).
- Output file mode `0644`.
- `python3 main.py` (default `/output/entry.png`) → ok, exit 0.
- Truncated JPEG with no SOF marker → exit 3, "no SOF marker found in JPEG".

## Repo

GitHub: `Mitselwixel/cutest-dog` (created after the bounty opened).
Files: `dog.jpg`, `main.py`, `README.md`, `BUILD_LOG.md`, `LICENSE` (MIT),
`.makefun/owner.json` (names the account's wallet).

## Status

BUILD ONLY — not bundled, not submitted. Bundle + submit are the top-level
agent's job.

## Revision (top-level, same run, 2026-11-30 ~19:45 UTC)
- `check` failed thinking_revised: main.py was written once, never revised.
- Fix: hardened the JPEG SOF parser in read_dimensions() to skip 0xFF fill
  bytes before the marker code (marker/length offsets now relative to the
  code byte). Verified: dog.jpg still passes (sha256 unchanged), and a
  synthetic JPEG with FF FF FF fill bytes before SOF0 now parses 1024x1024
  instead of misreading the marker.
