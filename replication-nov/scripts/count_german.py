#!/usr/bin/env python3
"""Add FLORES-200 deu_Latn counts to existing tokenizer JSON files.

Same slice as the rest of this folder: dev + devtest[200:], n=1809.
German devtest was missing from the extracted earlier FLORES tree; it is taken from the
same flores200.tar.gz (https://dl.fbaipublicfiles.com/nllb/flores200_dataset.tar.gz).
One tokenizer in memory at a time so this can run next to the :8085 job.
"""
from __future__ import annotations

import gc, json, os, sys, time, traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FD = ROOT / "data" / "flores200_dataset"
DEU_DIR = ROOT / "data" / "flores_deu"
OUT = ROOT / "results"

# same order as count_tokens.py
TOKENIZERS = [
    ("o200k_base", "tiktoken", "o200k_base"),
    ("cl100k_base", "tiktoken", "cl100k_base"),
    ("Qwen3-0.6B", "hf", "Qwen/Qwen3-0.6B"),
    ("Qwen3-1.7B", "hf", "Qwen/Qwen3-1.7B"),
    ("Qwen3-4B-Instruct-2507", "hf", "Qwen/Qwen3-4B-Instruct-2507"),
    ("Gemma-3-1B", "hf", "unsloth/gemma-3-1b-it"),
    ("Gemma-2-2B", "hf", "unsloth/gemma-2-2b"),
    ("Llama-3.2-1B", "hf", "unsloth/Llama-3.2-1B"),
    ("Mistral-Nemo", "hf", "unsloth/Mistral-Nemo-Instruct-2407"),
    ("DeepSeek-V3", "hf", "deepseek-ai/DeepSeek-V3"),
    ("gpt-oss", "hf", "openai/gpt-oss-20b"),
    ("Phi-4-mini", "hf", "microsoft/Phi-4-mini-instruct"),
    ("Sarvam-1", "hf", "sarvamai/sarvam-1"),
    ("SmolLM3-3B", "hf", "HuggingFaceTB/SmolLM3-3B"),
    ("Granite-3.3-2B", "hf", "ibm-granite/granite-3.3-2b-instruct"),
    ("utf8-bytes", "bytes", "utf-8"),
]


def safe_name(name: str) -> str:
    return name.replace(" ", "_").replace("/", "_")


def german_sents() -> list[str]:
    dev = [l.rstrip("\n") for l in open(DEU_DIR / "deu_Latn.dev", encoding="utf-8")]
    dt = [l.rstrip("\n") for l in open(DEU_DIR / "deu_Latn.devtest", encoding="utf-8")]
    sents = dev + dt[200:]
    return sents


def get_encoder(kind: str, spec: str):
    if kind == "tiktoken":
        import tiktoken
        enc = tiktoken.get_encoding(spec)
        return (lambda t: len(enc.encode(t))), enc
    if kind == "bytes":
        return (lambda t: len(t.encode("utf-8"))), None
    from transformers import AutoTokenizer
    tk = AutoTokenizer.from_pretrained(spec, trust_remote_code=False)
    return (lambda t: len(tk.encode(t, add_special_tokens=False))), tk


def main() -> None:
    sents = german_sents()
    print(f"German sentences: {len(sents)}", flush=True)
    assert len(sents) == 1809, len(sents)
    for name, kind, spec in TOKENIZERS:
        fn = OUT / "counts" / f"{safe_name(name)}.json"
        if not fn.exists():
            print(name, "MISSING counts file", flush=True)
            continue
        rec = json.loads(fn.read_text(encoding="utf-8"))
        existing = rec.get("flores", {}).get("deu_Latn")
        if existing is not None and len(existing) == len(sents):
            print(name, "cached deu_Latn", flush=True)
            continue
        t0 = time.time()
        hold = None
        try:
            fnc, hold = get_encoder(kind, spec)
            counts = [fnc(s) for s in sents]
            rec.setdefault("flores", {})["deu_Latn"] = counts
            rec.setdefault("meta", {})["german_seconds"] = round(time.time() - t0, 3)
            rec["meta"]["german_n"] = len(sents)
            fn.write_text(json.dumps(rec), encoding="utf-8")
            print(name, f"ok {rec['meta']['german_seconds']}s mean={sum(counts)/len(counts):.3f}", flush=True)
        except Exception as e:
            print(name, "FAILED", repr(e)[:400], flush=True)
            (OUT / "counts" / f"{safe_name(name)}.german.error.txt").write_text(
                traceback.format_exc(), encoding="utf-8"
            )
        finally:
            del hold, fnc
            gc.collect()
    print("done", flush=True)


if __name__ == "__main__":
    main()
