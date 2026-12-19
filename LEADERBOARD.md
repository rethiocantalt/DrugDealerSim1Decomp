# Leaderboard

This is the **only ranking** in the project - there are no tiers or restrictions.
It is regenerated automatically on every push to `main` by the `leaderboard`
GitHub Action (`checker/leaderboard.py`), from `tracker/functions.csv`.
Last tracker update: **2026-12-19 02:50** (UTC).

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

- **4,416** functions verified - **99,638** of 32,113,152 `.text` bytes (**0.310 %**)
- 1,468 byte-exact matches, 2,948 semantic-verified
- 917 logged failures (see `tracker/failures.csv`)

Progress:

```
------------------------ 0.310%
```

## Contributors

| # | solver | functions | bytes | byte-exact | semantic |
|---|---|---|---|---|---|
| 1 | Nuhhder | 4389 | 98,446 | 1445 | 2944 |
| 2 | mauselol | 27 | 1,192 | 23 | 4 |

## Models

| # | model | functions | bytes | byte-exact | semantic |
|---|---|---|---|---|---|
| 1 | Muse Ember 1.1 | 1894 | 47,350 | 628 | 1266 |
| 2 | SubQ Savant 1.4 | 1364 | 21,725 | 516 | 848 |
| 3 | Nemotron 3.5 Super VL | 578 | 16,382 | 96 | 482 |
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
| 32-63 | 522 | 17,702 |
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
| 2026-12-19 02:50 | 0x14023e860 | Dispatch | verified |
| 2026-12-19 02:50 | 0x14025f990 | CallVTableSlot9 | verified |
| 2026-12-19 02:50 | 0x140274b70 | VFunc0 | verified |
| 2026-12-19 02:50 | 0x140276230 | SetupCallbackAndInvoke3 | verified |
| 2026-12-19 02:50 | 0x1402782e0 | SetupCallbackAndInvoke | verified |
| 2026-12-19 02:50 | 0x140278310 | SetupCallbackAndInvoke2 | verified |
| 2026-12-19 02:50 | 0x140280e20 | Destructor | verified |
| 2026-12-19 02:50 | 0x14029d1b0 | Release | verified |
| 2026-12-19 02:50 | 0x14029e9f0 | void | verified |
| 2026-12-19 02:50 | 0x14029ea60 | void | verified |
| 2026-12-19 02:50 | 0x1402d1b40 | CanActivate | verified |
| 2026-12-19 02:50 | 0x1402d6940 | CallIndexedSlotForEach | verified |
| 2026-12-19 02:50 | 0x1402e4440 | IsSelfOrChildVirtual | verified |
| 2026-12-19 02:50 | 0x140312810 | DispatchPayload | verified |
| 2026-12-19 02:19 | 0x1401ee350 | InvokeCallback | verified |
