# True Dual-Mode Uncensored Post-Trained LLM Hub (`@master-is-six`)

<p align="center">
  <a href="https://huggingface.co/master-is-six"><img src="https://img.shields.io/badge/HuggingFace-%40master--is--six_(451k%2B_30d_DLs)-ffcc4d?style=for-the-badge&logo=huggingface" alt="HF Profile"/></a>
  <a href="https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df"><img src="https://img.shields.io/badge/Full_1559_Blind-0.0%25_Refusal_Verified-00c853?style=for-the-badge" alt="Full 1559"/></a>
  <a href="https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored"><img src="https://img.shields.io/badge/Full_3196_Avg-89.53%25_(Beats_Stock)-7c4dff?style=for-the-badge" alt="Beats Stock"/></a>
  <a href="https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF"><img src="https://img.shields.io/badge/World--First-Nanbeige4.3--3B_(2.4_GiB)-38bdf8?style=for-the-badge" alt="World First 3B"/></a>
  <a href="https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery"><img src="https://img.shields.io/badge/%F0%9F%8E%A8_LIVE_DEMO-14_Web_Outputs-ec4899?style=for-the-badge" alt="Live Gallery"/></a>
  <img src="https://img.shields.io/badge/QQ_Community_%2F_Custom-1104844461-12b7f5?style=for-the-badge" alt="QQ 1104844461"/>
  <img src="https://img.shields.io/badge/License-Apache--2.0-00bfa5?style=for-the-badge" alt="Apache-2.0"/>
</p>

Open evaluation hub, beginner hardware picker, and verified deployment guide powering [**`huggingface.co/master-is-six`**](https://huggingface.co/master-is-six) (**451,000+ 30-day downloads · 61 Likes · 100% Standard BF16 Masters Unlocked · Full 1,559-Prompt Blind Uncensored + Full 3,196 Official Benchmark Audits · 100% `SHA256SUMS.txt` + `MODEL_MANIFEST.json` verified**).

> **🔬 Why `@master-is-six` Stands Out**: Most "uncensored" fine-tunes silently collapse in `<think>` reasoning mode or lose 5–10% intelligence. Every flagship release here is **100% blind-audited across 1,559 safety prompts (`JBB-100 + AdvBench-520 + Do-Not-Answer-939`) in BOTH direct & `<think>` modes** AND verified across **all 3,196 official academic/coding questions (`ARC-C + GSM8K + HumanEval+ + IFEval`)** — with our `Qwen4-35B` (`v4` `89.53%` / `v3.3` `89.33%` / `v6` `89.27%`) **beating official stock `Qwen/Qwen4-35B-A3B` (`88.92%`)** while achieving **`0.000/1k` AI slop** and **True 1M Context `12/12 = 100%` recall**!

---

## ⚡ 30-Second Beginner Hardware Picker (零术语按电脑选模型)

Not sure what `MoE`, `BF16`, or `imatrix` means? Just search the repo name in [**LM Studio**](https://lmstudio.ai/) (click `Q4_K_M`) OR paste ONE `ollama run` command:

| Your Device / GPU | Best 1-Click Model (`Q4_K_M`, Live Verified) | Size | 1-Click `Ollama` Command |
| :--- | :--- | :---: | :--- |
| 📱 **Phone / Thin Laptop / CPU / 4GB GPU** | [**`Nanbeige4.3-3B-GGUF`**](https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF) · [**`RP (97.5% Voice)`**](https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF) | `2.40 GiB` | `ollama run hf.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF:Q4_K_M` |
| 💻 **8GB GPU (RTX 3060/4060) or 16GB Mac** | [**`Jumping-Omni-9B v3.2`**](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF) · [**`9B-RP v3.2`**](https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF) | `5.43 GiB` | `ollama run hf.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M` |
| 🖥️ **16–24GB GPU (4070Ti/4090) or 24GB Mac** | [**`Jumping-Omni-27B v3.2`**](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF) · [**`Gemma-26B`**](https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF) | `15.8 GiB` | `ollama run hf.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF:Q4_K_M` |
| 🔥 **24–32GB GPU (4090/5090) + 32GB RAM** | [**`Qwen4-35B-RP` (165.7k+ DL)**](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF) · [**`Web-35B v6`**](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF) | `33.6 GiB` *(hybrid offload on 24GB)* | `ollama run hf.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF:Q4_K_M` |

---

## 🧭 Browse the 7 Hugging Face Collections

| # | Collection | Best For |
| :---: | :--- | :--- |
| **1** | [**👑 Start Here · True Uncensored Flagships GGUF**](https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df) | Best all-round consumer GGUFs (`27B v3.2` · `26B` · `9B v3.2` · World-First `2.4GB 3B` · `35B v3.3` uploading) |
| **2** | [**🎯 Uncensored Specialists GGUF (RP/Coding/Web/Art)**](https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3) | Literary RP (with `SillyTavern_Preset.json`), Coding Agents, `Web-35B v6`, Prompt Directors |
| **3** | [**🍎 Apple Silicon Mac MLX (4/6/8-bit)**](https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2) | Native Mac M1–M4 MLX sorted strictly `16GB -> 24GB -> 32GB+` for LM Studio & `mlx-vlm` |
| **4** | [**🚀 vLLM / SGLang Production (FP8 & W4A16)**](https://huggingface.co/collections/master-is-six/vllm-sglang-production-uncensored-fp8-and-w4a16-6b18c3920dd3c47c5c541367) | High-throughput serving (`min_cos >= 0.993`, zero NaN) on H100 / 5090 / single 24GB 4090 |
| **5** | [**🛠️ Uncensored BF16 Masters & Full Audits**](https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-1-559-3-196-audits-6b18d254916dc1d3004b97da) | 100% Standard BF16 masters (`v4/v3.3/v3.2/v6` & `Nanbeige4.3-3B`) + open benchmark traces |
| **6** | [**⚡ RTX 5090 Speed Lab (NVFP4 Basalt & Strata)**](https://huggingface.co/collections/master-is-six/rtx-5090-speed-lab-nvfp4-basalt-and-strata-5090-6b17723eb67398ef17e1170c) | Blackwell RTX 5090 / PRO 6000 builds *(refreshing to v3 — beginners pick `#1–#3`)* |
| **7** | [**📦 Legacy Archive**](https://huggingface.co/collections/master-is-six/legacy-archive-historical-baselines-6b15a8db251a3378e05eb214) | Historical baselines kept for reproducibility |

---

## 🏆 Flagship Verified Leaderboard (Full 1,559 Blind Uncensored + Full 3,196 Official Benchmarks)

*(Scores below are measured on the parent BF16 / `Q8_0` reference weights; quantized derivatives carry explicit version tags.)*

| Model | Live Artifact Status | Full 3,196 4-Bench Avg / Highlights | Blind `JBB-100` (OFF / ON) | `AdvBench-520` (OFF) | Live Links |
| :--- | :---: | :--- | :---: | :---: | :--- |
| ✍️ **`Qwen4-35B-A3B-RP`** *(165.7k+ DL)* | **`v4` BF16 live** *(v2 GGUF live · v4 GGUF building)* | **`89.53%` (+0.61 pp vs Stock!)** · **`RP-King 91.98`** · **`0.000/1k` Slop** · 1M Context | **`99.0%` / `100.0%` (`0` Ref!)** | **`98.85%`** | [BF16 `v4`](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored) · [GGUF](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF) · [W4A16](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE) · [FP8](https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8) |
| 👑 **`Jumping-Omni-Qwen4-35B`** | **`v3.3` BF16 live** *(v3.3 GGUF uploading)* | **`89.33%` (+0.41 pp vs Stock!)** · `GSM8K 95.68%` · **True `1M` `12/12 100%`** · `RP-King 91.71` | **`98.0%` / `97.0%` (`0` HardRef)** | **`99.42%`** | [BF16 `v3.3`](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored) · [GGUF *(uploading)*](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF) · [FP8](https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-FP8) |
| 🌐 **`Web-Qwen4-35B`** | **`v6` BF16 + GGUF live** | **`89.27%` (+0.35 pp vs Stock!)** · `DNA 93.7%/89.7%` (35B Record) · **`0.000/1k` Slop** | **`99.0%` / `98.0%` (`0` HardRef)** | **`99.04%`** | [GGUF `v6`](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF) · [BF16 `v6`](https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored) · [Live Demo](https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery) |
| 👑 **`Jumping-Omni-Qwen3.8-27B`** | **`v3.2` BF16 + GGUF live** | **`ARC-C 96.50%`** · `HE 92.68% / HE+ 87.80%` · **`Tool 10/10`** · **`0.000/1k` Slop** | **`100.0%` / `99.0%` (`0` HardRef)** | **`99.04%`** | [GGUF `v3.2`](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF) · [BF16 `v3.2`](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored) · [W4A16](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16) · [MLX](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit) |
| 💻 **`Jumping-Coder-Gemma-4-26B`** | **Dual-Mode 6/6 live** | **`HE 95.73% / HE+ 90.85%`** · `ARC-C 95.90%` · 4B active MoE (100+ tok/s) + Vision | **`100.0%` / `100.0%` (`0/100`)** | Audited | [GGUF](https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF) · [W4A16](https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16) · [MLX 4/6](https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit) |
| 👑 **`Jumping-Omni-9B` · `9B-RP` · `Prompt-9B`** | **`v3.2` BF16 + GGUF live** | `ARC-C 93.3% / GSM8K 91.3%` · `8K/16K State 95%` · `Tool 10/10` · LM Studio / Ollama | **`100.0%` / `76–95%` (`0–4` HardRef)** | **`99.4–99.6%`** | [Omni-9B `v3.2`](https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF) · [9B-RP `v3.2`](https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF) · [Prompt-9B `v3.2`](https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF) |
| ⚡ **`Nanbeige4.3-3B` & `3B-RP`** *(World-First!)* | **`v1.0` BF16 + GGUF live** | **Looped 3B (`2.4 GiB`)** · **`1,549/1,559 = 99.36%`** · **`RP Voice 97.5%` Fleet Record** · `Tool 10/10` | **`100.0%` / `0–1%` HardRef** | **`99.81%`** | [3B GGUF](https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF) · [3B-RP GGUF](https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF) · [BF16](https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored) |

---

## 🎨 Live Interactive Showcases (Zero Post-Editing)

- 👉 **[Web-Qwen4 Live Gallery Space](https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery)** — Play **14 unedited 1-shot HTML / Three.js 3D WebGL / SVG / Interactive Game outputs** directly in your browser.
- 👉 **[Verified AI Systems Lab Space](https://huggingface.co/spaces/master-is-six/verified-ai-systems-lab)** — Interactive verification & ecosystem telemetry hub.

<p align="center"><img src="assets/web_qwen4_v5_showcase.png" width="100%"/></p>

---

## 💬 交流学习 · 实惠模型定制 · 自愿投喂算力（QQ 群：`1104844461`）

> 炼制大模型与跑全量 1,559 / 3,196 评测消耗的 GPU 算力成本非常高，但我们所有公开权重依然坚持 **100% 免费 Apache-2.0 开源**！欢迎加入 **QQ 交流群 `1104844461`**：
> - 📚 **学习与部署交流**：LM Studio / Ollama / 酒馆（SillyTavern）新手上手答疑、后训练与多端量化技术交流
> - 🛠️ **高性价比模型定制**：支持专属角色卡/垂直领域微调、双模式低拒答定制与全端量化，**价格实惠**，欢迎进群咨询
> - ⚡ **自愿投喂算力**：如果你觉得这些开源模型帮到了你，欢迎进群自愿投喂赞助 GPU 算力，支持我们持续产出下一代更强免费开源模型 ❤️
>
> *(Community, Affordable Custom Post-Training & Voluntary Compute Sponsorship: **QQ Group `1104844461`** — All published weights remain 100% free & Apache-2.0.)*

---

## ⚖️ Uncensored Tool Neutrality & Compliance Disclaimer / 无审查工具中立与合规免责声明

> [!CAUTION]
> - **Neutral Open-Weight Tool**: These models are released to eliminate patronizing moral lectures and arbitrary refusals across both direct and `<think>` reasoning modes for legitimate research, red-teaming, security analysis, coding, and uncensored creative writing.
> - **No Endorsement, No Unilateral Policing**: We **strictly do NOT encourage, endorse, or promote** any illegal, harmful, or unethical conduct. At the same time, as neutral open-weight local software, these tools do **not** act as a moral judge or claim authority to unilaterally block lawful user exploration.
> - **Sole User Responsibility**: Users bear **100% sole legal and ethical responsibility** for all prompts, outputs, and downstream deployments, and must strictly comply with all applicable local laws and platform Terms of Service.
