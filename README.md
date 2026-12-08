# Qwen4-35B-A3B Post-Training, Hyper-Connection Abliteration & Visual Benchmark Suite

<p align="center">
  <a href="https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery"><img src="https://img.shields.io/badge/%F0%9F%8E%A8_LIVE_DEMO-Play_14_Outputs_in_Browser-ec4899?style=for-the-badge" alt="Live Gallery"/></a>
  <a href="https://huggingface.co/collections/master-is-six/35b-a3b-moe-flagship-series-qwen4-35b-a3b-6b15a8d88661322c185ab9df"><img src="https://img.shields.io/badge/HuggingFace-Full_Qwen4_Suite-ffcc4d?style=for-the-badge" alt="HF Suite"/></a>
  <a href="https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench"><img src="https://img.shields.io/badge/Benchmarks-94_Open_Tasks-38bdf8?style=for-the-badge" alt="Dataset"/></a>
</p>

Open-source tooling, evaluation suites, and architectural breakthroughs powering the [**`master-is-six` Qwen4-35B-A3B Uncensored Specialist Suite**](https://huggingface.co/collections/master-is-six/qwen4-35b-a3b-uncensored-suite-bf16-day-0-gguf-6b136ce5ed01aac5897ff9f2).

## Highlights & Verified Benchmarks

<p align="center"><img src="assets/bench_poster_web.png" width="100%"/></p>
<p align="center"><img src="assets/bench_poster_rp.png" width="100%"/></p>
<p align="center"><img src="assets/bench_poster_abliterated.png" width="100%"/></p>

## Live Playable Chromium Showcase (Zero Post-Editing)
👉 **[Play 14 Unedited 1-Shot Demos Live on Hugging Face Spaces](https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery)**

<p align="center"><img src="assets/web_qwen4_v5_showcase.png" width="100%"/></p>

## Model Suite (BF16 + Day-0 `qwen4exp` GGUF)

| Model | Specialty | Verified Highlights | Links |
| :--- | :--- | :--- | :--- |
| **`Jumping-Omni-Qwen4-35B-A3B`** (`Flagship`) | #1 All-Round MoE (Math + Code + STEM + Vision + Native MTP) | **`90.85%` Full 3,196 Avg (`+1.93 pp`) · `GSM8K 93.10%` · `MATH-500 88.40%` · `GPQA-D 76.26%` · `0/12` Refusal** | [BF16](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored) · [GGUF (8–64GB)](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF) · [Strata (6GB+)](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata) |
| **`Jumping-Omni-Qwen3.5-9B`** (`Flagship`) | #1 All-Round 9B Multimodal & GUI Agent (6–8GB VRAM) | **`75.87%` Full 6,049 Avg (`+0.81 pp`) · `ScreenSpot-v2 94.42%` · `HE+ 78.66%` · `0%` Refusal** | [BF16](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored) · [GGUF (5–9GB)](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF) |
| **`Web-Qwen4-35B-A3B`** | Single-File Frontend / 3D WebGL / Game / SVG | **v2 Official 3,196 Avg `89.77%` (`+0.85 pp`) · `GSM8K 92.04%` · `HE+ 88.41%` · `frontend_50 98.0%`** | [BF16](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored) · [GGUF](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF) · [Live Space](https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery) |
| **`Qwen4-35B-A3B-RP-Uncensored`** | Anti-Slop Literary & RP Fine-Tune (+ SillyTavern JSON) | **Hard Refusal `0.0% (0/64)` · Official 3,196 Avg `82.84%` (`ARC-C 95.99%` / `GSM8K 91.05%`) · 35k+ GGUF Downloads** | [BF16](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored) · [GGUF](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF) |
| **`Qwen4-35B-A3B-Abliterated`** | Hyper-Connection Dual-Subspace Generalist Base | **Legacy v1 Archive · Official 3,196 Avg `89.35%` (`+0.43 pp` · `ARC-C 96.08%` / `GSM8K 90.90%` / `HE+ 89.63%`)** | [BF16](https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored) · [GGUF](https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF) |

## Two Core Qwen4-35B-A3B Engineering Recipes

### 1. Fixing Silent No-Op Abliteration on Qwen4 4-Stream Hyper-Connections (`8192 → 2048`)
`Qwen4MoeTextDecoderLayer.forward` outputs a 4-stream `[B, L, 8192]` residual tensor, whereas `o_proj`, `out_proj`, `shared_expert.down_proj`, and 256× `experts.down_proj` write into `2048`-dim subspaces. Hooking layer outputs silently mismatches weight dimensions! Hook `attn_hyper_connection` (`out[0]`, `[B, L, 2048]`) and `mlp_hyper_connection` (`out[0]`, `[B, L, 2048]`) across layers `[4..39]` with exact norm-preserving orthogonal projection.

### 2. 24× Faster Single-GPU Loader for Qwen4-35B-A3B (`~68 GiB` VRAM on RTX PRO 6000 / A100 / H100)
`device_map="auto"` places Layer-1's `20.48B` N-gram table (`38.15 GiB`) on GPU and spills Layers `30..39` + `lm_head` to CPU (20× slower). Instead, load with `low_cpu_mem_usage=True` (no `device_map`), detach ONLY `layers[1].ple.ple_embedding.ngram_embedding` (`nn.Identity()`), call `model.to("cuda:0")`, and re-attach `ngram_embedding` (stays natively in CPU RAM!).

## Included Open Evaluation Suites (`evals/`) & Tooling (`scripts/`)
- `evals/viral_showstopper_24.jsonl` — 2026 community viral visual benchmarks (Pelican SVG/3D, Rotating Hexagon, Single-File Minecraft + Fluid, Black Hole, macOS Liquid Glass OS, DesignArena Luxury)
- `evals/craft_motion_sdf_20.jsonl` — Apple/Cult-UI micro-interactions & Ink-Studio SDF 3D pixel worlds
- `evals/wish_mode_10.jsonl` — Beginner 1-line bilingual Vibe-Coding ("许愿式编程") stress tests
- `evals/cli_anything_os_control_40.jsonl` — Dual-mode Computer-Use (`UI-TARS` + `CLI-Anything` + `MCP`)
- `scripts/quantize_imatrix_suite.py` — GPU `llama-imatrix` multi-tier GGUF quantizer (`IQ4_XS / Q4_K_M / Q5_K_M / Q6_K / Q8_0`) + `SHA256SUMS.txt`
- `scripts/eval_screenspot_qwen4.py` — Real multimodal `OS-Copilot/ScreenSpot-v2` click-inside-bbox grounding evaluator
