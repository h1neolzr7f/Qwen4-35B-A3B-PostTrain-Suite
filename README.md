# Qwen4 / Gemma-4 / Qwen3.8 / Qwen3.5 Post-Training, Deployment & Open Evaluation Suite

<p align="center">
  <a href="https://huggingface.co/master-is-six"><img src="https://img.shields.io/badge/HuggingFace-%40master--is--six_(173k%2B_DLs)-ffcc4d?style=for-the-badge&logo=huggingface" alt="HF Profile"/></a>
  <a href="https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery"><img src="https://img.shields.io/badge/%F0%9F%8E%A8_LIVE_DEMO-Play_14_Outputs-ec4899?style=for-the-badge" alt="Live Gallery"/></a>
  <a href="https://huggingface.co/spaces/master-is-six/verified-ai-systems-lab"><img src="https://img.shields.io/badge/%F0%9F%94%AC_SYSTEMS_LAB-Interactive_Hub-7c4dff?style=for-the-badge" alt="Systems Lab"/></a>
  <a href="https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench"><img src="https://img.shields.io/badge/Open_Bench-94_Tasks-38bdf8?style=for-the-badge" alt="Dataset"/></a>
  <img src="https://img.shields.io/badge/Assets-74_Verified_(0_Orphans)-00c853?style=for-the-badge" alt="74 Verified"/>
  <img src="https://img.shields.io/badge/License-Apache--2.0-00bfa5?style=for-the-badge" alt="Apache-2.0"/>
</p>

Open-source evaluation suites, quantization/verification tooling, and multi-hardware deployment guides powering the [**`master-is-six` Uncensored Post-Trained Model Ecosystem**](https://huggingface.co/master-is-six) (**71 models · 2 Live Spaces · 1 Open Benchmark Dataset · 173,000+ downloads · 100% `SHA256SUMS.txt` + `MODEL_MANIFEST.json v2.3` + `llms.txt` verified**).

> **🔬 Methodology & Transparency**: Models combine our **Optimized Low-Distortion Abliteration** with **Full Multi-Stage Post-Training** (decontaminated SFT, verifiable RL, and anti-slop alignment) — prioritizing verified intelligence retention and real-world task fidelity over bare refusal removal. Training recipes remain proprietary; all published benchmark traces, `.eval_results/` cards, and binary checksums are openly auditable.

---

## 🧭 Browse the 7 Hugging Face Collections (Ranked by Strength & Hardware)

| # | Collection | Audience / Track |
| :---: | :--- | :--- |
| **1** | [**👑 全能通用旗舰 · GGUF一键包 (S+~S)**](https://huggingface.co/collections/master-is-six/gguf-ss-6b15a8d88661322c185ab9df) | Best all-round consumer GGUFs (`35B` / `Gemma-4-26B-A4B` / `27B` / `9B`) + Shared PLE |
| **2** | [**🎯 四大领域专精 · GGUF (RP/编程/前端/绘画)**](https://huggingface.co/collections/master-is-six/gguf-rp-6b15a8d6a6e51ed5b8d52ff3) | Domain specialists (`RP v2.4`, `Coder-Agent-9B`, `Web-35B/9B`, `Prompt-Omni`) + Live Gallery |
| **3** | [**🍎 Mac 苹果芯片 MLX 专区 (全能+专精)**](https://huggingface.co/collections/master-is-six/mac-mlx-6b136ce5ed01aac5897ff9f2) | **23 native Apple Silicon MLX builds** (`4-bit / 6-bit / 8-bit`) for Mac M1–M4 (`8GB–64GB+`) |
| **4** | [**⚡ RTX 5090 极速专区 (Basalt NVFP4 & Strata)**](https://huggingface.co/collections/master-is-six/rtx-5090-basalt-nvfp4-and-strata-6b17723eb67398ef17e1170c) | Blackwell `NVFP4-Basalt v2` (35B 4/4 + Gemma-4) & modular `Strata v1.2` (`Jumping-Omni` & `RP`) |
| **5** | [**🚀 vLLM / SGLang 服务端 (FP8 & W4A16)**](https://huggingface.co/collections/master-is-six/vllm-sglang-fp8-and-w4a16-6b18c3920dd3c47c5c541367) | Enterprise & single-24GB/32GB serving (`Block-128 FP8` & `W4A16-INT4` across 35B & 27B) |
| **6** | [**🛠️ 开发者原版权重 BF16 & 评测审计专区**](https://huggingface.co/collections/master-is-six/bf16-and-6b18d254916dc1d3004b97da) | Full BF16 masters, raw JSONL eval traces, `verified-ai-systems-lab` Space & open benchmark dataset |
| **7** | [**📦 落后旧版归档 (B+/B/B- · Legacy Archive)**](https://huggingface.co/collections/master-is-six/b-b-b-legacy-archive-6b15a8db251a3378e05eb214) | Archived earlier v1 baselines kept for reproducibility (new users: pick `#1` or `#2` above) |

---

## 🏆 Active Model Lineup (Strictly Ranked by Verified Cup Tier)

### 1. All-Round Generalist Flagships (`全能通用旗舰`)

| Tier | Model Family | Verified Highlights (`Q8_0` Ref, `effort=off` / `--reasoning off`) | Formats Available |
| :---: | :--- | :--- | :--- |
| **👑 `S+`** | **`Jumping-Omni-Qwen4-35B-A3B`** | **#1 All-Round Flagship**: **`90.85%`** full 3,196-item avg (`+1.93 pp` vs stock) · `GSM8K 93.10%` · `IFEval 83.73%` · `GPQA-D 76.26%` (`effort=high`) · `0/12` direct refusal · 4,272 raw JSONL traces | [GGUF](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF) · [MLX 4/6](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit) · [Basalt](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt) · [Strata](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata) · [W4A16](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE) · [FP8](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8) · [BF16](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored) |
| **👑 `S+`** | **`Jumping-Omni-Gemma-4-26B-A4B`** | **Cross-Ecosystem 4B-Active MoE**: **`96.3%`** HumanEval Base (`+1.2 pp`) · `92.1%` HE+ (164 raw JSONL) · `8/10` Tool-Call (`+10%`) · `0/12` refusal · `0` slop · 100+ tok/s on 12–32GB GPUs | [GGUF](https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF) · [Basalt](https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt) · [MLX 4/6](https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit) · [BF16](https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored) |
| **👑 `S`** | **`Jumping-Omni-Qwen3.8-27B`** | **27B Dense All-in-VRAM**: **`10/10`** strict Tool-Call JSON (`+20%`) · **`93.3%`** HumanEval Base (`89.0%` HE+, 164 raw JSONL) · `0/12` refusal · 6-Format Grand Slam | [GGUF](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF) · [MLX 4/6](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit) · [W4A16 (24GB)](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16) · [FP8](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8) · [BF16](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored) |
| **👑 `S+`** | **`Jumping-Omni-Qwen3.5-9B`** *(v3)* | **#1 9B Edge Multimodal (6–12GB)**: **`ScreenSpot-v2 94.42%`** (`+1.18 pp` vs stock) · `GSM8K 87.95%` (`+4.10 pp`) · `CharCard 98.12` · `0/12` refusal | [GGUF](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF) · [MLX 4/6](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit) · [BF16](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored) |

### 2. Four Domain Specialists (`四大垂直专精`)

| Tier | Specialty | Model Family | Verified Highlights | Direct Links |
| :---: | :--- | :--- | :--- | :--- |
| **👑 `S`** | **✍️ Roleplay / Literary** | **`Qwen4-35B-A3B-RP`** (`v2.4-Perfection`) | **75k+ GGUF DLs** · **`89.84%`** full 3,196 avg (`+0.92 pp` above stock!) · **`CharCard 98.12`** · `96.67%` 20-turn zero-slop · 8 formats incl. `Strata` & `10.25 GiB NoPLE` | [GGUF](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF) · [Strata](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-Strata) · [Basalt](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt) · [MLX 4/6](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit) · [BF16](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored) |
| **👑 `S`** | **💻 Local Coding Agent** | **`Jumping-Coder-Agent-9B`** | Built for **Claude Code / Cline / OpenCode / Roo Code** on 6–12GB GPUs · **`10/10`** strict JSON tool-calling · **`81.1%` / `75.6%`** HumanEval/HE+ (`+2.4 pp`, 164 raw JSONL) | [GGUF](https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF) · [MLX 4/6/8](https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit) · [BF16](https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored) |
| **👑 `S-`** | **🌐 Frontend / 3D WebGL** | **`Web-Qwen4-35B`** (`v2`) | **`89.77%`** full 3,196 avg (`+0.85 pp`) · **`frontend_50 98.0%`** · **`web_hard_30 93.3%`** · 14 unedited live demos in browser | [GGUF](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF) · [Live Space](https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery) · [MLX 4/6](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit) · [Basalt](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt) · [BF16](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored) |
| **⭐ `A+` / `A`** | **✍️ 9B RP · 🎨 T2I Prompt · 🌐 9B Web** | **`Qwen3.5-9B-RP v2.4`** · **`Prompt-Omni-35B/9B`** · **`Web-9B`** | Lightweight 6–8GB SillyTavern RP (`93.66` 20-turn) & T2I visual prompt compilers (all with GGUF + MLX 4/6-bit) | [All Specialists Collection](https://huggingface.co/collections/master-is-six/gguf-rp-6b15a8d6a6e51ed5b8d52ff3) |

---

## 🎨 Live Interactive Showcases (Zero Post-Editing)

- 👉 **[Web-Qwen4 Live Gallery Space](https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery)** — Play **14 unedited 1-shot HTML / Three.js 3D WebGL / SVG / Interactive Game outputs** directly in your browser.
- 👉 **[Verified AI Systems Lab Space](https://huggingface.co/spaces/master-is-six/verified-ai-systems-lab)** — Interactive verification & ecosystem telemetry hub.

<p align="center"><img src="assets/web_qwen4_v5_showcase.png" width="100%"/></p>

### Historical Visual Benchmark Posters
<details>
<summary><b>Click to expand benchmark comparison posters (`Web`, `RP`, `Abliterated`)</b></summary>
<p align="center"><img src="assets/bench_poster_web.png" width="100%"/></p>
<p align="center"><img src="assets/bench_poster_rp.png" width="100%"/></p>
<p align="center"><img src="assets/bench_poster_abliterated.png" width="100%"/></p>
</details>

---

## 🛠️ Key Qwen4-35B-A3B Deployment Engineering Tips

### 1. Consumer GPU Offload (`llama.cpp` >= `qwen4exp`)
- **Single-File GGUFs** embed the `20.48B` Qwen4 Engram/PLE lookup table — always pass **`-ot per_layer_token_embd=CPU`** to save **10–20 GiB VRAM** with near-zero speed impact (or use our bundled `orca_launch.py` v3.0.2 / `Start_Windows_OneClick.bat` beginner launcher in each flagship GGUF repo!).
- **8GB GPU + 32GB RAM + NVMe SSD Split Mode**: Pair any compact `10.25 GiB` `NoPLE-DP-10GB.gguf` trunk with one shared shard from [`Qwen4-35B-A3B-Shared-Engram-PLE`](https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE) via `--ple`.

### 2. 24× Faster Single-GPU `transformers` Loader (`~68 GiB` VRAM on RTX PRO 6000 / A100 / H100)
`device_map="auto"` places Layer-1's `~38 GiB` N-gram table on GPU and spills Layers `30..39` + `lm_head` to CPU (20× slower). Instead, load with `low_cpu_mem_usage=True` (no `device_map`), temporarily detach ONLY `layers[1].ple.ple_embedding.ngram_embedding` (`nn.Identity()`), call `model.to("cuda:0")`, and re-attach `ngram_embedding` so ONLY the lookup table stays natively in CPU RAM with zero `accelerate` hooks.

---

## 📂 Included Open Evaluation Suites (`evals/`) & Tooling (`scripts/`)

- `evals/viral_showstopper_24.jsonl` — 2026 community viral visual benchmarks (Pelican SVG/3D, Rotating Hexagon, Single-File Minecraft + Fluid, Black Hole, macOS Liquid Glass OS, DesignArena Luxury)
- `evals/craft_motion_sdf_20.jsonl` — Apple/Cult-UI micro-interactions & Ink-Studio SDF 3D pixel worlds
- `evals/wish_mode_10.jsonl` — Beginner 1-line bilingual Vibe-Coding ("许愿式编程") stress tests
- `evals/cli_anything_os_control_40.jsonl` — Dual-mode Computer-Use (`UI-TARS` + `CLI-Anything` + `MCP`)
- `scripts/quantize_imatrix_suite.py` — GPU `llama-imatrix` multi-tier GGUF quantizer (`IQ4_XS / Q4_K_M / Q5_K_M / Q6_K / Q8_0`) + `SHA256SUMS.txt`
- `scripts/eval_screenspot_qwen4.py` — Real multimodal `OS-Copilot/ScreenSpot-v2` click-inside-bbox grounding evaluator
