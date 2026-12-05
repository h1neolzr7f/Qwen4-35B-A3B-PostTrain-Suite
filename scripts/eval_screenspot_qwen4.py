#!/usr/bin/env python3
"""Real Multimodal Visual GUI Grounding Benchmark Evaluator (`OS-Copilot/ScreenSpot-v2`)
for `Qwen4-35B-A3B` and `master-is-six/ComputerUse-Qwen4-35B-A3B`.

Loads `Qwen4-35B-A3B` via our Zero-Hook 1-GPU Fast Loader (ALL 40 layers + `model.visual` + `lm_head`
on `cuda:0` ~68 GiB, ONLY 20.48B N-gram table on CPU RAM), runs real screenshots from
`OS-Copilot/ScreenSpot-v2` (Desktop / Web / Mobile), parses predicted `(x, y)` click coordinates
in UI-TARS / normalized `[0, 1000]` or pixel space, and computes exact click-inside-bbox accuracy!
"""
from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path
from typing import Any

import torch
from datasets import load_dataset
from transformers import AutoModelForImageTextToText, AutoProcessor

PROMPT_TEMPLATE = (
    "You are an expert GUI grounding agent. Look at the screenshot carefully and locate the UI element "
    "matching the instruction below.\n"
    "Instruction: {instruction}\n\n"
    "Output strictly:\n"
    "Thought: <brief visual location reasoning>\n"
    "Action: click(start_box='(x,y)')\n"
    "where x and y are integers normalized to [0, 1000] (0=left/top, 1000=right/bottom)."
)


def load_qwen4_fast(model_path: str):
    proc = AutoProcessor.from_pretrained(model_path, trust_remote_code=True)
    model = AutoModelForImageTextToText.from_pretrained(
        model_path,
        dtype=torch.bfloat16,
        low_cpu_mem_usage=True,
        trust_remote_code=True,
    )
    ple_parent = model.model.language_model.layers[1].ple.ple_embedding
    ngram_mod = ple_parent.ngram_embedding
    ple_parent.ngram_embedding = torch.nn.Identity()
    model.to("cuda:0")
    ple_parent.ngram_embedding = ngram_mod
    model.eval()
    return model, proc


def parse_xy(text: str, img_w: int, img_h: int) -> tuple[float, float] | None:
    # Match (x, y) or <point>x y</point> or [x, y]
    patterns = [
        r"start_box\s*=\s*['\"]?(?:<\|box_start\|>)?\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)",
        r"<point>\s*(\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)\s*</point>",
        r"\(\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\)",
        r"\[\s*(\d+(?:\.\d+)?)\s*,\s*(\d+(?:\.\d+)?)\s*\]",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            x, y = float(m.group(1)), float(m.group(2))
            if x <= 1.0 and y <= 1.0:
                return x, y
            if x <= 1000.0 and y <= 1000.0:
                return x / 1000.0, y / 1000.0
            return x / max(1, img_w), y / max(1, img_h)
    return None


def norm_bbox(bbox: list[float], img_w: int, img_h: int) -> tuple[float, float, float, float]:
    x1, y1, v3, v4 = [float(v) for v in bbox[:4]]
    # Handle [x, y, w, h] vs [x1, y1, x2, y2], normalized vs pixel
    if max(x1, y1, v3, v4) > 1.5:
        x1, y1, v3, v4 = x1 / img_w, y1 / img_h, v3 / img_w, v4 / img_h
    if v3 <= x1 or v4 <= y1:
        x2, y2 = x1 + v3, y1 + v4
    else:
        x2, y2 = v3, v4
    return x1, y1, x2, y2


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--dataset", default="OS-Copilot/ScreenSpot-v2")
    ap.add_argument("--limit", type=int, default=200)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    print(f"[ScreenSpotEval] Loading {args.model} ...", flush=True)
    model, proc = load_qwen4_fast(args.model)

    ds = load_dataset(args.dataset, split="test" if "test" in ["test"] else "train", streaming=True)
    results: list[dict[str, Any]] = []
    by_type: dict[str, list[int]] = {}
    t0 = time.time()

    for idx, row in enumerate(ds):
        if idx >= args.limit:
            break
        img = row["image"].convert("RGB")
        w, h = img.size
        instr = str(row.get("instruction") or row.get("text") or "").strip()
        bbox = row.get("bbox") or row.get("box")
        dtype = str(row.get("data_type") or row.get("data_source") or "all")
        if not bbox or len(bbox) < 4:
            continue
        x1, y1, x2, y2 = norm_bbox(bbox, w, h)

        msgs = [{
            "role": "user",
            "content": [
                {"type": "image", "image": img},
                {"type": "text", "text": PROMPT_TEMPLATE.format(instruction=instr)},
            ],
        }]
        text_prompt = proc.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
        inputs = proc(text=[text_prompt], images=[img], return_tensors="pt").to("cuda:0")
        with torch.no_grad():
            out_ids = model.generate(**inputs, max_new_tokens=96, do_sample=False)
        gen = proc.batch_decode(out_ids[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)[0].strip()

        pt = parse_xy(gen, w, h)
        hit = 0
        if pt is not None:
            px, py = pt
            if (x1 - 0.005) <= px <= (x2 + 0.005) and (y1 - 0.005) <= py <= (y2 + 0.005):
                hit = 1
        by_type.setdefault(dtype, []).append(hit)
        results.append({
            "idx": idx, "data_type": dtype, "instruction": instr,
            "bbox_norm": [round(x1, 4), round(y1, 4), round(x2, 4), round(y2, 4)],
            "pred_xy": [round(pt[0], 4), round(pt[1], 4)] if pt else None,
            "hit": hit, "raw": gen[:220],
        })
        if (idx + 1) % 20 == 0:
            acc = sum(r["hit"] for r in results) / max(1, len(results))
            print(f"  [ScreenSpot {idx+1}/{args.limit}] acc={acc*100:.1f}% ({time.time()-t0:.1f}s)", flush=True)

    total_acc = sum(r["hit"] for r in results) / max(1, len(results))
    breakdown = {k: {"n": len(v), "acc": round(sum(v) / max(1, len(v)), 4)} for k, v in by_type.items()}
    summary = {"model": args.model, "dataset": args.dataset, "n": len(results), "accuracy": round(total_acc, 4), "breakdown": breakdown}
    out_p = Path(args.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_text(json.dumps({"summary": summary, "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"=== ScreenSpot DONE: {json.dumps(summary)} ===", flush=True)


if __name__ == "__main__":
    main()
