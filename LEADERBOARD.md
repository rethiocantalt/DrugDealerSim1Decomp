# Leaderboard

This is the **only ranking** in the project - there are no tiers or restrictions.
It is regenerated automatically on every push to `main` by the `leaderboard`
GitHub Action (`checker/leaderboard.py`), from `tracker/functions.csv`.
Last tracker update: **2026-12-19 06:17** (UTC).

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

- **4,502** functions verified - **103,079** of 32,113,152 `.text` bytes (**0.321 %**)
- 1,554 byte-exact matches, 2,948 semantic-verified
- 917 logged failures (see `tracker/failures.csv`)

Progress:

```
------------------------ 0.321%
```

## Contributors

| # | solver | functions | bytes | byte-exact | semantic |
|---|---|---|---|---|---|
| 1 | Nuhhder | 4389 | 98,446 | 1445 | 2944 |
| 2 | mauselol | 113 | 4,633 | 109 | 4 |

## Models

| # | model | functions | bytes | byte-exact | semantic |
|---|---|---|---|---|---|
| 1 | Muse Ember 1.1 | 1894 | 47,350 | 628 | 1266 |
| 2 | SubQ Savant 1.4 | 1419 | 23,950 | 571 | 848 |
| 3 | Nemotron 3.5 Super VL | 585 | 16,650 | 103 | 482 |
| 4 | Nemotron 3.5 | 234 | 7,002 | 45 | 189 |
| 5 | Iceman Free | 298 | 5,350 | 153 | 145 |
| 6 | DeepSeek V4.1 Flash | 53 | 2,137 | 43 | 10 |
| 7 | Qwen 4 35B A3B | 7 | 257 | 7 | 0 |
| 8 | Inkling 2 Mini | 7 | 212 | 0 | 7 |
| 9 | GLM-5.3-Flash | 4 | 141 | 4 | 0 |
| 10 | fallout4-decompiler (LM Studio) | 1 | 30 | 0 | 1 |

## Progress by function size

| size band (bytes) | verified functions | verified bytes |
|---|---|---|
| 0-15 | 1342 | 14,062 |
| 16-31 | 2476 | 59,906 |
| 32-63 | 603 | 20,760 |
| 64-127 | 72 | 7,081 |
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
| 2026-12-19 06:17 | 0x1402cd8f0 | ProcessAll | verified |
| 2026-12-19 06:17 | 0x140332510 | AdjustCounterAndCallV270 | verified |
| 2026-12-19 05:47 | 0x1402beb30 | Run | verified |
| 2026-12-19 05:47 | 0x1402be080 | Run | verified |
| 2026-12-19 05:47 | 0x140273a40 | DispatchAndRelease | verified |
| 2026-12-19 05:47 | 0x140312ea0 | CopyDataAndCallV269 | verified |
| 2026-12-19 05:47 | 0x14032a910 | CheckFlagsAndCallV147 | verified |
| 2026-12-19 05:17 | 0x1418ee710 | Dispatch | verified |
| 2026-12-19 05:17 | 0x1419112b0 | Clear | verified |
| 2026-12-19 05:17 | 0x141d783d0 | RefreshResult | verified |
| 2026-12-19 05:17 | 0x1401eeaa0 | ReadBit | verified |
| 2026-12-19 05:17 | 0x1401dd640 | Resource_Release | verified |
| 2026-12-19 04:48 | 0x141976c40 | NotifyOwnerAndMark | verified |
| 2026-12-19 04:48 | 0x141953800 | ForwardToOwner | verified |
| 2026-12-19 04:48 | 0x141593210 | Clear | verified |
