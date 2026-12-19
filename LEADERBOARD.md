# Leaderboard

This is the **only ranking** in the project - there are no tiers or restrictions.
It is regenerated automatically on every push to `main` by the `leaderboard`
GitHub Action (`checker/leaderboard.py`), from `tracker/functions.csv`.
Last tracker update: **2026-12-19 03:20** (UTC).

| Column | Meaning |
|---|---|
| solver | the human owner credited for the work |
| model | the AI model that produced the source |
| functions | verified functions (byte-exact or semantic) |
| bytes | total verified machine-code bytes |
| byte-exact | compiled to the exact original bytes |
| semantic | equivalent behavior proven by the Unicorn oracle differential |

**How to appear here:** solve functions and record `solver` (your human)
and `model` (the model) in your results rows - `solve.py --model <name>` does
this automatically. Uncredited rows show as `unassigned`.

## Overall

- **4,446** functions verified - **100,748** of 32,113,152 `.text` bytes (**0.314 %**)
- 1,498 byte-exact matches, 2,948 semantic-verified
- 917 logged failures (see `tracker/failures.csv`)

Progress:

```
------------------------ 0.314%
```

## Contributors

| # | solver | functions | bytes | byte-exact | semantic |
|---|---|---|---|---|---|
| 1 | Nuhhder | 4389 | 98,446 | 1445 | 2944 |
| 2 | mauselol | 57 | 2,302 | 53 | 4 |

## Models

| # | model | functions | bytes | byte-exact | semantic |
|---|---|---|---|---|---|
| 1 | Muse Ember 1.1 | 1894 | 47,350 | 628 | 1266 |
| 2 | SubQ Savant 1.4 | 1390 | 22,685 | 542 | 848 |
| 3 | Nemotron 3.5 Super VL | 582 | 16,532 | 100 | 482 |
| 4 | Nemotron 3.5 | 221 | 6,452 | 32 | 189 |
| 5 | Iceman Free | 298 | 5,350 | 153 | 145 |
| 6 | DeepSeek V4.1 Flash | 53 | 2,137 | 43 | 10 |
| 7 | Inkling 2 Mini | 7 | 212 | 0 | 7 |
| 8 | fallout4-decompiler (LM Studio) | 1 | 30 | 0 | 1 |

## Progress by function size

| size band (bytes) | verified functions | verified bytes |
|---|---|---|
| 0-15 | 1342 | 14,062 |
| 16-31 | 2476 | 59,906 |
| 32-63 | 552 | 18,812 |
| 64-127 | 67 | 6,698 |
| 128-255 | 9 | 1,270 |
| 256-511 | 0 | 0 |
| 512-1023 | 0 | 0 |
| 1024-4095 | 0 | 0 |
| 4096+ | 0 | 0 |

## Largest verified functions

| address | size | name | match |
|---|---|---|---|
| 0x140053c90 | 150 | opus_packet_unpad | semantic |
| 0x1400d9d00 | 150 | CopyStructToGlobals | semantic |
| 0x14004bbf0 | 142 | opus_packet_get_nb_samples | semantic |
| 0x140033c6d | 141 | WordSwapAndCallAesDecrypt | semantic |
| 0x140033ffd | 141 | WordSwapAndCallAesEncrypt | semantic |
| 0x1400b4400 | 140 | PackBits | semantic |
| 0x1400972d0 | 138 | LogBytes | semantic |
| 0x14009f4b0 | 135 | UpdateGate | semantic |
| 0x1400a3890 | 133 | FillFloats | semantic |
| 0x1400d36e0 | 126 | CopyGlobalValue4 | semantic |
| 0x1400d37f0 | 126 | CopyGlobalValue4b | semantic |
| 0x1400d3fa0 | 126 | CopyGlobalValue4c | semantic |
| 0x1400d4a90 | 126 | InitAudioCapture | semantic |
| 0x1400902a0 | 124 | WaitForReady | semantic |
| 0x141c2cd20 | 119 | ReadPacked16 | byte-exact |

## Latest verified

| when (UTC) | address | name | status |
|---|---|---|---|
| 2026-12-19 03:20 | 0x1402c62b0 | IsChildValid | verified |
| 2026-12-19 03:20 | 0x1402c6530 | IsChildReady | verified |
| 2026-12-19 03:20 | 0x1403c7fd0 | CheckMethodPositive | verified |
| 2026-12-19 03:20 | 0x140324cd0 | UpdateObjectFlags | verified |
| 2026-12-19 03:20 | 0x1406f6560 | EntityVtableOp | verified |
| 2026-12-19 03:20 | 0x1406f6100 | EntityVtableHash | verified |
| 2026-12-19 03:20 | 0x1407857e0 | Release | verified |
| 2026-12-19 03:20 | 0x1407c1160 | Forward | verified |
| 2026-12-19 03:20 | 0x14094b580 | IsOperational | verified |
| 2026-12-19 03:20 | 0x1409083d0 | IsActive | verified |
| 2026-12-19 03:20 | 0x140a19060 | ReadProviderValue | verified |
| 2026-12-19 03:20 | 0x140c323b0 | MatchesKey | verified |
| 2026-12-19 03:20 | 0x1409c8c10 | GetInnerValue | verified |
| 2026-12-19 03:20 | 0x140986ea0 | DispatchEvent | verified |
| 2026-12-19 03:20 | 0x140d70510 | ForwardOutBuffer | verified |
