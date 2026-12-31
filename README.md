# Small model cage match

People make big claims about small models. This repo is how I tested a few of them on one RTX 3090: 12 coding problems, two tries each, graded by tests the model never sees. Everything is here, including all the models' answers, so you can check the scores or run the match yourself.

**Watch the matches:** ISTA vs Fable on [X](https://x.com/mycal_1/status/2133256626715107708) or [YouTube](https://youtu.be/DjtOSngTXpk), then ISTA vs stock on [YouTube](https://youtu.be/0C8dOgFJNAs), then ISTA vs gpt-oss 20B on [YouTube](https://youtu.be/dos02w2hEp0), then Bonsai 2.5 vs Gemma 4 12B on [YouTube](https://youtu.be/hTZU7lmeg18), then DeepSeek R1 Distill 14B vs Gemma 4 12B on [YouTube](https://youtu.be/yA9dnKtXjI4), then Inkling 2 Mini vs stock Qwen4 on [YouTube](https://youtu.be/ShCzqCvW1Bk), then ISTA vs full-size Qwen4 on [YouTube](https://youtu.be/0HGwlbl6jQg), then Glimmer 1.5 vs Inkling 2 Mini on [YouTube](https://youtu.be/sO0aTX7tkT0), then the gauntlet, Glimmer 1.5 against every model on the 3090, on [YouTube](https://youtu.be/xeN7VRYebJw), then how small Glimmer 1.5 can get, at 3-bit and 2-bit, on [YouTube](https://youtu.be/_p8OFn7yxJY), then the 3090 Leaderboard, all 31 models, on [YouTube](https://youtu.be/kdOWuAwqsQM), then Mistral 5 Nano vs Glimmer 1.5, on a Mac Studio, on [YouTube](https://youtu.be/nFJLzTMvVM4).

## The 3090 Leaderboard

Every model that ran on the RTX 3090, all on the same 12 problems, two tries each. Watch it on [YouTube](https://youtu.be/kdOWuAwqsQM).

![The 3090 Leaderboard: 31 models that fit a 24 GB RTX 3090, ranked by problems solved out of 24](images/3090-leaderboard.png)

The scores come straight from the graded answers in `results/`. `python3 tools/leaderboard.py` redraws the chart after a new run (it needs `pip install cairocffi`). Models with the same score are ordered by VRAM, lowest first. Glimmer 1.5 and Inkling 2 Mini ran five tries each for the title, so they're ranked on their first two like everyone else. Models that only fit the Mac Studio (full-size Qwen4, Glimmer 1.5 at BF16, Cascade 3 at full size, Mistral 5 Nano, Fable at 8-bit, Laguna-S 2.1) aren't on it. A rerun can move a score by a few points (see "What to expect" below), so read a gap of one or two as a tie.

## Parts one and two: ISTA vs Fable, ISTA vs stock

All three contenders are builds of Qwen4-35B-A3B.

| | ISTA, 3-bit | Stock, 4-bit | Fable, 4-bit |
|---|---|---|---|
| **Solved** | **17 of 24** | **18 of 24** | **8 of 24** |
| Python | 14 of 18 | 16 of 18 | 7 of 18 |
| C | 3 of 6 | 2 of 6 | 1 of 6 |
| VRAM with 64K context | 14.6 GB | 21.2 GB | 19.2 GB |
| Tokens per second | 116 | 124 | 124 |
| Minutes per solved problem | 3.6 | 2.9 | 3.2 |

- **ISTA** is [ISTA-DASLab's GSQ-RCO IQ3_XXS](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF).
- **Stock** is the [Q4_K_M from lmstudio-community](https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-GGUF).
- **Fable** is a [community coding tune](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF) at IQ4_XS.

ISTA and stock are one problem apart, which on a test this small is a draw. ISTA got there on about 6 GB less VRAM. Stock and Fable are both 4-bit, so Fable's low score is probably down to the tune, not the bits.

**Correction, 17 December 2026:** Fable's score is 8, not the 7 in the first version of this page and in the X video. The YouTube videos show the right score. On one problem it wrote a draft, then corrected itself, and the grader tested the draft. No other score changed.

## Part three: ISTA vs gpt-oss 20B

gpt-oss 20B is OpenAI's open model from August 2025, and for a long time it was the one to run on a single card. Here it takes on ISTA, sixteen months newer. ISTA's 24 runs are the same ones as above. Watch it on [YouTube](https://youtu.be/dos02w2hEp0).

| | ISTA, 3-bit | gpt-oss 20B | gpt-oss 20B, high reasoning |
|---|---|---|---|
| **Solved** | **17 of 24** | **12 of 24** | 14 of 24 |
| Python | 14 of 18 | 10 of 18 | 12 of 18 |
| C | 3 of 6 | 2 of 6 | 2 of 6 |
| VRAM with 64K context | 14.6 GB | 12.2 GB | 12.2 GB |
| Time for 24 runs | 61 minutes | 16 minutes | 100 minutes |
| Minutes per solved problem | 3.6 | 1.4 | 7.2 |

- **gpt-oss 20B** is the [MXFP4 file from lmstudio-community](https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF), in OpenAI's own 4-bit format.
- **The match** is gpt-oss at its default reasoning, medium, the same as every other model here. It uses the sampling OpenAI recommends: temperature 1.0, top-p 1.0 and no top-k.
- **On high reasoning** it solved two more but took six times as long, and seven of its answers ran out of room at 50,000 tokens.

ISTA wins by five. On a test this size, one run can swing by about that much, so part of that lead may be luck. gpt-oss is much quicker, though: 1.4 minutes per solved problem.

## Part four: Bonsai 2.5 vs Gemma 4 12B

How low can you go? Bonsai 2.5 takes a 27B model and stores every weight as -1, 0 or +1. Gemma 4 12B is less than half its size, at a normal 4 bits. Bonsai's parent, Qwen3.8 27B at 4 bits, ran too, for scale. Watch it on [YouTube](https://youtu.be/hTZU7lmeg18).

| | Bonsai 2.5, ternary | Gemma 4 12B, 4-bit | Qwen3.8 27B, 4-bit (Bonsai's parent) |
|---|---|---|---|
| **Solved** | **14 of 24** | **8 of 24** | 18 of 24 |
| Python | 11 of 18 | 7 of 18 | 14 of 18 |
| C | 3 of 6 | 1 of 6 | 4 of 6 |
| VRAM with 64K context | 9.9 GB | 7.7 GB | 17.8 GB |
| Time for 24 runs | 262 minutes | 56 minutes | 379 minutes |
| Minutes per solved problem | 18.7 | 7.0 | 21.0 |

- **Bonsai 2.5** is [PrismML's Ternary Bonsai 2.5 27B](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF), the Q2_0 file, which runs in stock llama.cpp.
- **Gemma 4 12B** is [Unsloth's UD-Q4_K_XL](https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF) of Google's QAT model, which was trained for 4 bits. It uses the sampling Google recommends: top-k 64.
- **Qwen3.8 27B** is the [Q4_K_M from lmstudio-community](https://huggingface.co/lmstudio-community/Qwen3.8-27B-GGUF).

Bonsai wins by six, a bit more than the swing of about five that one run can show. Gemma is much quicker, though, and 7 of Bonsai's 24 answers ran out of room at 50,000 tokens. Crushed to three values, Bonsai kept 14 of its parent's 18, on a little over half the memory.

## Part five: DeepSeek R1 Distill 14B vs Gemma 4 12B

In January 2025, DeepSeek's R1 Distill models put R1's reasoning into small Qwen models, and the name was everywhere. Here the 14B takes on Gemma 4 12B, part four's loser. Watch it on [YouTube](https://youtu.be/yA9dnKtXjI4). Gemma's 24 runs are the same ones as in part four.

| | R1 Distill 14B, 4-bit | Gemma 4 12B, 4-bit |
|---|---|---|
| **Solved** | **2 of 24** | **8 of 24** |
| Python | 2 of 18 | 7 of 18 |
| C | 0 of 6 | 1 of 6 |
| VRAM with 64K context | 15.1 GB | 7.7 GB |
| Time for 24 runs | 85 minutes | 56 minutes |

- **R1 Distill 14B** is the [Q4_K_M from lmstudio-community](https://huggingface.co/lmstudio-community/DeepSeek-R1-Distill-Qwen-14B-GGUF), at temperature 0.6 as DeepSeek recommends. It solved only the expiring cache, on both tries.
- **Every DeepSeek-named model scored 0 to 3:**

| Model | Solved |
|---|---|
| R1 Distill 7B, 6-bit | 0 of 24 |
| DeepSeek V4 Pro on Qwen3.5 4B, 4-bit (community distill) | 0 of 24 |
| DeepSeek V4 Pro on Qwen3.5 9B, 4-bit (community distill, the original upload) | 0 of 24 |
| DeepSeek V4 Pro on Qwen3.5 9B, 6-bit (its uncensored remix) | 0 of 24 |
| R1 Distill 14B, 4-bit | 2 of 24 |
| R1 Distill 32B, 4-bit (on the Mac Studio: it doesn't fit a 24 GB card at 64K context) | 3 of 24 |

The "DeepSeek V4 Pro" models are community distills onto Qwen3.5, not DeepSeek's own releases. All their answers are in `answers/part5`.

## Part six: Inkling 2 Mini vs stock Qwen4

Inkling 2 Mini came out of Thinking Machines on 20 November 2026. Here it takes on the stock 4-bit Qwen4 from part two. Watch it on [YouTube](https://youtu.be/ShCzqCvW1Bk). The stock model's 24 runs are the same ones as above.

| | Inkling 2 Mini, 4-bit | Stock Qwen4, 4-bit |
|---|---|---|
| **Solved** | **21 of 24** | **18 of 24** |
| Python | 18 of 18 | 16 of 18 |
| C | 3 of 6 | 2 of 6 |
| VRAM with 64K context | 18.0 GB | 21.2 GB |
| Time for 24 runs | 95 minutes | 53 minutes |
| Minutes per solved problem | 4.5 | 2.9 |

- **Inkling 2 Mini** is the [Q4_K_M from lmstudio-community](https://huggingface.co/lmstudio-community/Inkling-2-Mini-GGUF): 26.4B parameters, 3.4B active, with the match's sampling settings.
- It is the first model here to pass every Python problem on both tries. Both of its COBS answers ran out of room at 50,000 tokens.

Inkling wins by three, which is inside the swing one run can show. The stock model is quicker per solved problem.

## Part seven: ISTA vs full size, on a Mac Studio

ISTA-DASLab's card says their 3-bit build reaches 100.2% of the full-size model's task average. The full-size BF16 model is about 113 GB of files and doesn't fit on a 3090, so this match ran on a Mac Studio (M5 Ultra, 96 GB, the same llama.cpp commit built for Metal), with five tries each instead of two. Watch it on [YouTube](https://youtu.be/0HGwlbl6jQg).

| | ISTA, 3-bit | Full size, BF16 |
|---|---|---|
| **Solved, all 60 runs** | **33 of 60** | **39 of 60** |
| Tries 1 and 2 | 12 of 24 | 15 of 24 |
| Tries 3 to 5 | 21 of 36 | 24 of 36 |
| Python | 28 of 45 | 34 of 45 |
| C | 5 of 15 | 5 of 15 |
| Time for 60 runs | 145 minutes | 220 minutes |

- **Full size led in both batches,** and its whole lead is in Python. ISTA kept about 85% of its score.
- **Not ISTA-DASLab's setup.** They measured at reasoning effort xhigh with the BF16 n-gram table. This used the default reasoning, and ISTA ran with the smaller IQ4_NL table, as in parts one to three. Full size has its own BF16 table in its files.
- **The machine matters.** The same ISTA files and seeds scored 17 of 24 on the 3090 and 12 of 24 on the Studio, and none of the 24 answers came out the same. That's why this match used five tries.

Six problems in 60 is a clearer gap than any single 24-run match here, but part of it could still be luck.

## Part eight: Glimmer 1.5 vs Inkling 2 Mini, for the title

Meta released Muse Glimmer 1.5, a dense 30B open-weights model, on 18 December 2026. Two days later it took on the champ, Inkling 2 Mini, on the same RTX 3090, with five tries each for the title. Inkling's tries 1 and 2 are the same runs as in part six. Watch it on [YouTube](https://youtu.be/sO0aTX7tkT0).

| | Glimmer 1.5, 4-bit | Inkling 2 Mini, 4-bit |
|---|---|---|
| **Solved, all 60 runs** | **58 of 60** | **50 of 60** |
| Tries 1 and 2 | 23 of 24 | 21 of 24 |
| Tries 3 to 5 | 35 of 36 | 29 of 36 |
| Python | 44 of 45 | 41 of 45 |
| C | 14 of 15 | 9 of 15 |
| Runs at the 50,000-token limit | 0 | 7 |
| Tokens, all 60 runs | 655,286 | 1,299,318 |
| VRAM with 64K context | 15.0 GB | 18.0 GB |
| Time for 60 runs | 255 minutes | 260 minutes |

- **Glimmer 1.5** is [Meta's own INT4 GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF) (Q4_K), at top-k 64 as Meta recommends, with its speed-up draft model off. Its chat template defaults to reasoning effort xhigh, so the default reasoning here is its highest setting.
- **The COBS codec decided it.** Glimmer passed it on 4 of 5 tries. Inkling went 0 for 5: four answers ran out of room at 50,000 tokens and one failed a test. They're in `answers/part8/*/c_cobs__*.json`.
- **Full size, on the Mac Studio:** the [BF16 GGUF](https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF) solved all 24 of tries 1 and 2. Meta's 4-bit file solved 23.
- **Meta's chart** has Glimmer 1.5 at 74.1 and Inkling at 48.2 on DeepSWE v1.1, a different test. Here the gap is smaller, but the winner is the same.

Eight problems in 60 is wider than part seven's six, and Glimmer led in both batches.

## The gauntlet: the other 11

The [recap video](https://youtu.be/xeN7VRYebJw) puts Glimmer 1.5 against all 23 models it has beaten on this card. Twelve of them have answers in parts one to eight. The other 11 ran on the same 3090 with the same settings, two tries each, but never got a part of their own. Here they are.

| Model | Solved | Python | C |
|---|---|---|---|
| Gemma 4 31B QAT, Google's own 4-bit | **17 of 24** | 13 of 18 | 4 of 6 |
| Muse Glimmer 30B (version 1.0), Meta's 4-bit | **17 of 24** | 14 of 18 | 3 of 6 |
| Gemma 4 31B, 4-bit | **16 of 24** | 13 of 18 | 3 of 6 |
| Qwen3.6-35B-A3B, 4-bit | **13 of 24** | 11 of 18 | 2 of 6 |
| Qwen3.6-27B, 4-bit | **13 of 24** | 10 of 18 | 3 of 6 |
| Gemma 4 26B-A4B, 4-bit | **8 of 24** | 6 of 18 | 2 of 6 |
| Qwen3.5-27B Claude Opus distill, 4-bit | **6 of 24** | 6 of 18 | 0 of 6 |
| GLM-4.7-Flash, 4-bit | **4 of 24** | 3 of 18 | 1 of 6 |
| Bonsai 27B, 1-bit | **4 of 24** | 4 of 18 | 0 of 6 |
| Gemma 4 E4B, 4-bit | **3 of 24** | 2 of 18 | 1 of 6 |
| Qwen3.5-9B, 4-bit | **1 of 24** | 1 of 18 | 0 of 6 |

- **Three files have been replaced** on Hugging Face since. `download.sh` fetches the uploads the match used: Gemma 26B from April, Gemma E4B from July and Glimmer 1.0 from August.
- **The Opus distill's maker has removed its Q4_K_S** from his repo. `download.sh` fetches a copy from another repo, and the SHA-256 check proves it's the same file, byte for byte.
- **GLM ran out of room** at 50,000 tokens on 9 of its 24 runs.

## Glimmer 1.5 at 3-bit and 2-bit

After part eight, posts on X claimed Glimmer 1.5 holds up below 4 bits, one saying a 3-bit build beats Meta's own 4-bit. These are Magnitude's IQ3_XXS and IQ2_XXS files, run on the same 3090 with five tries each, against part eight's 4-bit runs. Watch it on [YouTube](https://youtu.be/_p8OFn7yxJY).

| | 4-bit, Meta | 3-bit, Magnitude | 2-bit, Magnitude |
|---|---|---|---|
| **Solved, all 60 runs** | **58 of 60** | **59 of 60** | **56 of 60** |
| Tries 1 and 2 | 23 of 24 | 23 of 24 | 23 of 24 |
| Tries 3 to 5 | 35 of 36 | 36 of 36 | 33 of 36 |
| Python | 44 of 45 | 44 of 45 | 44 of 45 |
| C | 14 of 15 | 15 of 15 | 12 of 15 |
| Runs at the 50,000-token limit | 0 | 0 | 3 |
| Tokens, all 60 runs | 655,286 | 765,976 | 1,114,736 |
| VRAM with 64K context | 15.0 GB | 10.9 GB | 8.5 GB |
| Time for 60 runs | 255 minutes | 310 minutes | 416 minutes |

- **3-bit lost nothing here.** 59 to 58 is a tie, in 4 GB less, for about 17% more tokens. Its one miss is its first Patch tool try.
- **2-bit is where it cracks,** on the hardest C problem. It failed the COBS codec on 3 of 5 tries, two of them out of room at 50,000 tokens, and it used 70% more tokens than the 4-bit. It still beat Inkling's 50 of 60 from part eight, in 8.5 GB.
- **Same settings as part eight:** top-k 64 and the default reasoning, which for Glimmer is xhigh.

## Nemotron Cascade 3

A post on X said Nvidia's Nemotron-Labs Cascade 3 30B-A3B beat Claude Opus 5 on Terminal-Bench 2.1, 85.3 to 84.6. Nvidia's own card lists the 85.3 next to Qwen4 at 85.7 and Inkling 2 Mini at 71.6, and doesn't compare it with Claude.

| | 4-bit, on the 3090 | Full size, on the Mac Studio |
|---|---|---|
| **Solved** | **11 of 24** | **9 of 24** |
| Python | 9 of 18 | 8 of 18 |
| C | 2 of 6 | 1 of 6 |
| Tokens | 317,502 | 394,114 |
| Time | 30 minutes | 64 minutes |

- **The 4-bit is [mradermacher's Q4_K_S](https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-GGUF)** (21.9 GB). Cascade's layer sizes don't divide into K-quant blocks, so its Q4_K_M is 24.5 GB and doesn't fit the card.
- **Full size didn't do better,** so the low score isn't the 4-bit's fault. Two problems apart on 24 runs is noise.
- **There's no full-size GGUF to download.** I converted Nvidia's weights with the converter from the match's llama.cpp commit:

```bash
hf download nvidia/Nemotron-Labs-Cascade-3-30B-A3B --revision 69f8b672dd1512d2c3025183798d2276ef400c52 --local-dir cascade3-hf
pip install -r llama.cpp/requirements/requirements-convert_hf_to_gguf.txt
python3 llama.cpp/convert_hf_to_gguf.py cascade3-hf --outtype bf16 --outfile models/Nemotron-Labs-Cascade-3-30B-A3B-BF16.gguf
```

Mine came out at 63,181,504,448 bytes, SHA-256 `8488a198ae70e160af71c7e50c8c87c1fd599f22784260cba133888e43ea0780`.

## Mistral 5 Nano (NemoChonk), on a Mac Studio

Posts on X called Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) the best local model overall, at the level of Claude Opus 5.5 at low effort. It has 95B parameters, about 7B active per token, so it doesn't fit a 24 GB card at any size: even Unsloth's 2-bit file is 26.8 GB. It ran on the Mac Studio as [Unsloth's UD-Q8_K_XL](https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF) (58.1 GB), which keeps Mistral's MXFP4 experts and the rest at BF16, a lossless conversion of Mistral's checkpoint.

It ran five tries per problem, like the title fight, so it can be set next to Glimmer 1.5's 60 runs from part eight. Watch it on [YouTube](https://youtu.be/nFJLzTMvVM4).

| | Mistral 5 Nano, full quality (Mac Studio) | Glimmer 1.5, 4-bit (RTX 3090) |
|---|---|---|
| **Solved, 60 runs** | **54 of 60** | **58 of 60** |
| Tries 1 and 2 | 22 of 24 | 23 of 24 |
| Tries 3 to 5 | 32 of 36 | 35 of 36 |
| Python | 39 of 45 | 44 of 45 |
| C | 15 of 15 | 14 of 15 |
| Runs at the 50,000-token limit | 5 | 0 |
| Tokens | 979,519 | 655,286 |
| Time | 264 minutes | 255 minutes |
| Model file | 58.1 GB | 15.7 GB |

- **The Patch tool beat it every time:** all five tries ran out of room at 50,000 tokens. Its only other miss is the calculator, on try 4. It solved every C problem on every try.
- **Glimmer 1.5's two misses** in part eight were the COBS codec (try 2) and the calculator (try 5).
- **Mistral's sampling:** temperature 1.0, top-p 1.0, min-p 0.005, top-k off, and its default reasoning effort, high.
- **A newer llama.cpp.** The match build (`08c00f2be`, 15 December) is older than the model, so this ran on `50283ac0e` (21 December). Every other model here ran on `08c00f2be`, and each answer file records its commit.
- **On this test,** a 95B model at near full precision scored four fewer than Glimmer 1.5 at 4-bit, from a file nearly four times the size. The two ran on different machines with different llama.cpp builds, and the same model can move a few points between machines, so read the gap as Glimmer ahead, not as a precise margin.

## Two Qwen3.8 remixes: Sabi-Noema 1.5 and Loyal 6GB

Two remixes of Qwen3.8-27B, which solved 18 of 24 as it comes in part four. Each needs its makers' own patch to llama.cpp, so each ran on its own build, with the match's settings otherwise, on the same RTX 3090.

| | Sabi-Noema 1.5, 4-bit | Qwen3.8 27B, 4-bit | Loyal 6GB, ternary |
|---|---|---|---|
| **Solved** | **23 of 24** | **18 of 24** | **4 of 24** |
| Python | 18 of 18 | 14 of 18 | 4 of 18 |
| C | 5 of 6 | 4 of 6 | 0 of 6 |
| Runs at the 50,000-token limit | 1 | 4 | 17 |
| Tokens | 447,217 | 852,261 | 1,133,631 |
| Time | 299 minutes | 379 minutes | 599 minutes |
| VRAM with 64K context | 19.8 GB | 17.8 GB | 8.6 GB |
| File | 16.6 GB | 16.8 GB | 6.2 GB |

- **[Sabi-Noema 1.5](https://huggingface.co/sabicap/sabi-noema-1.5-GGUF)** is sabicap's post-training of Qwen3.8-27B, and it runs its middle layers (16 to 48) a second time on every token, which its makers call LoopRes. Stock llama.cpp runs each layer once, so the patch matters: the startup log of the patched build says `loopres = R=2`. It solved every Python problem and one more C problem than plain Qwen3.8, on about half the tokens. Its one miss is the COBS codec's second try, out of room. On tries 1 and 2 that ties the three Glimmer 1.5 builds at the top of the leaderboard.
- **[Loyal 6GB](https://huggingface.co/LoyalAI/loyal-6gb)** packs Qwen3.8-27B into ternary weights, a 6.2 GB file. Its makers suggest a presence penalty of 1.5 for tool-call chats and lowering it for exact code, so the first run used none. It got stuck repeating itself in its reasoning: 0 of its first 15 answers, 13 of them out of room, saved in `answers/remix-pp0`. With the penalty at 1.5 it stopped repeating but still thinks past the limit: 17 of its 24 answers ran out of room, and it solved the expiring cache and the bug hunt, both tries each.

To run them, build each one's llama.cpp. `./download.sh sabinoema15` and `./download.sh loyal6gb` fetch the patches into `models/` along with the models.

```bash
git clone https://github.com/ggml-org/llama.cpp llama.cpp-sabi && cd llama.cpp-sabi
git checkout cbe28bb3cb0758f0c566a9a3561766821aeb0748 && git apply ../models/llama_cpp_loopres.patch
cmake -B build -DGGML_CUDA=ON -DCMAKE_BUILD_TYPE=Release && cmake --build build -j --target llama-server && cd ..
LLAMA_SERVER=$PWD/llama.cpp-sabi/build/bin/llama-server ./cagematch.py run sabinoema15
```

Loyal is the same with commit `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c` and `models/llama-cpp-explicit-post.patch`.

## Also ran

Three more runs that didn't get a video.

| | Where | Solved | Python | C |
|---|---|---|---|---|
| Fable 5 Coding Distilled, 8-bit | Mac Studio | **9 of 24** | 8 of 18 | 1 of 6 |
| Gemma 4 12B QAT, Unsloth's July upload | RTX 3090 | **8 of 24** | 7 of 18 | 1 of 6 |
| poolside Laguna-S 2.1, 4-bit | Mac Studio | **6 of 24** | 5 of 18 | 1 of 6 |

- **Fable at 8-bit** solved 9, against 8 at 4-bit in part one, which backs up the guess that Fable's low score is the tune, not the bits. It ran on the Mac Studio, and part seven shows the same files can score differently there, so take the one-point difference loosely.
- **Gemma's July upload** is the rerun mentioned under "What this doesn't show": all 24 answers are word for word the same as part four's, reasoning included.
- **Laguna-S 2.1** is 71 GB at 4-bit, so it only fits the Mac Studio. One of its answers ran out of room at 50,000 tokens.

## Check the scores (no GPU)

You need Python 3.9 or newer and Docker. This regrades the saved answers and takes a minute or two.

```bash
git clone https://github.com/lowerpower/small-model-cage-match
cd small-model-cage-match
./cagematch.py selftest     # every reference solution must pass
./cagematch.py grade        # regrade all 72 answers and print the scoreboard
./cagematch.py grade --set part3   # part three: gpt-oss's 48 answers
./cagematch.py grade --set part4   # part four: Bonsai, Gemma and Qwen3.8's 72 answers
./cagematch.py grade --set part5   # part five: the DeepSeek-named models, 24 answers each
./cagematch.py grade --set part6   # part six: Inkling's 24 answers
./cagematch.py grade --set part7   # part seven: ISTA and full size, 60 answers each
./cagematch.py grade --set part8   # part eight: Glimmer 1.5 and Inkling, 60 each, and Glimmer at BF16, 24
./cagematch.py grade --set gauntlet         # the gauntlet's other 11 models, 24 answers each
./cagematch.py grade --set glimmer-lowbit   # Glimmer 1.5 at 3-bit and 2-bit, 60 each
./cagematch.py grade --set cascade3         # Cascade 3 at 4-bit and full size, 24 each
./cagematch.py grade --set nemochonk        # Mistral 5 Nano, 60 answers
./cagematch.py grade --set also-ran         # also ran: Fable at 8-bit, Gemma's July upload, Laguna-S 2.1
./cagematch.py grade --set remix            # Sabi-Noema 1.5 and Loyal 6GB, 24 each
./cagematch.py grade --set remix-pp0        # Loyal 6GB's first run, without a presence penalty, 15 answers
```

## Run the match yourself

You need an NVIDIA card with 24 GB (16 GB should do for ISTA, gpt-oss, Bonsai or Gemma), about 32 GB of RAM, and Docker for the grading. The full-size model from part seven needs a machine with 96 GB or more; I used a Mac Studio, with llama.cpp built the same way minus `-DGGML_CUDA=ON` (Metal is on by default).

**1. Build llama.cpp.** The match used commit `08c00f2be` (15 December 2026). Qwen4 needs a build from December 2026 or later.

```bash
git clone https://github.com/ggml-org/llama.cpp && cd llama.cpp
git checkout 08c00f2be
cmake -B build -DGGML_CUDA=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build -j --target llama-server
export LLAMA_SERVER=$PWD/build/bin/llama-server
```

**2. Download a model.** The script checks each file against the SHA-256 of the one I used.

```bash
./download.sh ista      # or fable, stock, gptoss20, bonsai25, gemma12, qwen38, inkling2 or qwen4full
```

| Model | Download | Time for 24 runs on a 3090 |
|---|---|---|
| `ista` | 27 GB | 61 minutes |
| `fable` | 31 GB | 26 minutes |
| `stock` | 36 GB | 53 minutes |
| `gptoss20` | 12 GB | 16 minutes (100 on high reasoning, as `gptoss20high`) |
| `bonsai25` | 7.7 GB | 262 minutes |
| `gemma12` | 6.7 GB | 56 minutes |
| `qwen38` | 16.8 GB | 379 minutes |
| `inkling2` | 17.5 GB | 95 minutes |
| `qwen4full` | 113 GB | doesn't fit; 79 minutes on a Mac Studio (220 for 60 runs) |

`ista` and `fable` share an 11.5 GB n-gram table, so the second of the two is a smaller download.

**3. Run it and grade it.** Answers are saved one by one. If you stop it, the same command picks up where it left off.

```bash
./cagematch.py run ista
./cagematch.py grade --set mine
```

**What to expect.** Try 1 uses seed 1, try 2 uses seed 2. When I reran two ISTA problems on the same card with the same llama.cpp build, the answers came back word for word the same, reasoning included. A different GPU, driver or build will probably give different answers, because the models run at temperature 1.0, the setting they are made for. Up to about five points either way is normal.

## Test another model

Any OpenAI-compatible server works (llama.cpp, LM Studio, vLLM and so on). Start yours, then:

```bash
./cagematch.py run my-model --url http://127.0.0.1:1234/v1 --api-model "name-your-server-uses"
./cagematch.py grade --set mine
```

Give it at least 64K of context. To have the script start llama.cpp for you instead, add the model to `models.json`. If its makers recommend other sampling settings, put them under `"sampling"`. `"template"` passes options to the chat template, such as gpt-oss's reasoning effort.

Useful options: `--task csv_parse` runs one problem, `--tries 5` adds seeds 3 to 5 for a steadier score, and `--set NAME` keeps experiments apart.

## How it works

- **The problems** are in `tasks/`, one folder each, with the prompt, the test and a reference solution. Nine are in Python: a cron scheduler, an expiring cache, an interval set, a CSV parser, version ranges, a build planner, a calculator, a patch tool and a bug hunt. Three are in C: a ring buffer, a COBS codec and PPP framing.
- **The model** sees only the prompt, once, with no tools and no second chance.
- **A pass** means every check in that problem's test holds. There is no partial credit.
- **Settings** are the same for every model: 64K context, q8_0 KV cache, temperature 1.0, top-p 0.95, top-k 20, default reasoning effort, up to 50,000 tokens per answer, seeds 1 and 2, MTP off. The one exception is sampling a model's makers ask for: gpt-oss uses top-p 1.0 and no top-k, as OpenAI recommends, and Gemma uses top-k 64, as Google recommends.
- **The grader** runs each answer in a container with no network, a read-only disk, no privileges, and limits on memory and time. C code is compiled with the address and undefined-behavior sanitizers.
- **The benefit of the doubt** goes to the model. Its own demo lines are dropped before grading, and if a C answer leaves out a struct that the prompt already showed, the grader puts it back. If a model corrects itself, its final version counts, and an answer written in pieces is put back together.

Saved answers are in `answers/match/` (the 72 from parts one and two), `answers/part3/` (gpt-oss, both reasoning levels), `answers/part4/` (Bonsai, Gemma and Qwen3.8), `answers/part6/` (Inkling), `answers/part7/` (ISTA and full size, five tries each, on the Mac Studio) and `answers/mtp-on/`, with the model's reasoning included. Grades are in `results/`.

## What this doesn't show

- **It is a small test.** With 24 runs each, a single run can swing by about five problems, so smaller gaps are noise. ISTA against Fable is a real gap. ISTA against stock is not, and ISTA against gpt-oss is in between. Bonsai against Gemma, at six, is probably real. Inkling against stock, at three, is not. Glimmer against Inkling, 58 to 50 over 60 runs each, is real. Glimmer's 3-bit against its 4-bit, 59 to 58, is not.
- **Part seven only partly tests the claim that 3-bit matches full precision.** The BF16 model doesn't fit on this card, so it ran on a Mac Studio, at the default reasoning, with ISTA on the smaller n-gram table. ISTA-DASLab used the highest reasoning effort and the full-size table.
- **The top is crowded.** Glimmer 1.5 at three sizes and Mistral 5 Nano all solved 22 or 23 of tries 1 and 2. This set tells weak models from good ones better than it tells good from great.
- **Low-bit Glimmer is one quantizer's files.** Other 2-bit and 3-bit builds may do better or worse.
- **Mistral 5 Nano ran on a newer llama.cpp** than every other model, because the match build is older than it.
- **The n-gram tables differ.** Stock carries its own inside the file. ISTA and Fable shared the smaller IQ4_NL one.
- **One ISTA answer ran out of room** at 50,000 tokens and counts as a fail.
- **Gemma ran on Unsloth's June upload.** In July, Unsloth updated the file with Google's official chat template. `download.sh` fetches the June file the match used. I reran all 24 on the July file, and the answers came back word for word the same, reasoning included, so Gemma's 8 holds on either file. Those answers are in `answers/also-ran/gemma12new`.
- **The tests are public now,** so later models may have seen them in training. Trust results from older models more. They went public on 16 December 2026, two days before Glimmer 1.5 came out.

## Four things worth a look

**The comment that cost a point.** ISTA's second CSV parser works, but an example in its docstring contains `""hi"""`. Those three quotes end the docstring early, and the file won't run. Take the docstring out and the same code passes every check. It's in `answers/match/ista/csv_parse__2.json`.

**The minus sign.** gpt-oss's first calculator can't read `2^-1`. Instead of 0.5 it stops with `Unexpected token ('OP', '-')`. Its second try gets it right. It's in `answers/part3/gptoss20/expr_eval__1.json`.

**Sixteen minutes, no code.** Bonsai's first cron scheduler thinks for 16 minutes, reaches the 50,000-token limit and never writes any code. Gemma solves the same problem in under three. It's in `answers/part4/bonsai25/cron_next__1.json`.

**MTP speculative decoding.** It is faster, about 140 to 170 tokens per second here, and it shouldn't change the answers. With it on, ISTA solved 11 instead of 17, while Fable solved 7 both ways. That could still be chance, so the match was run with it off. To try it, add `--mtp`:

```bash
./cagematch.py grade --set mtp-on               # regrade my MTP runs
./cagematch.py run ista --mtp --set my-mtp      # do your own
```

## License

MIT for the code, problems and tests. The saved answers are model output, and the models have their own licenses.
