#!/usr/bin/env python3
"""Count tokens on FLORES replication slice + frozen code-mixed set.

Resumable per tokenizer. No model weights. Failures are recorded.
"""
from __future__ import annotations

import json, os, sys, time, traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FD = ROOT / "data" / "flores200_dataset"
CM = ROOT / "data" / "code_mixed.json"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)
(OUT / "counts").mkdir(exist_ok=True)

LANGS = [
    "eng_Latn", "tel_Telu", "hin_Deva", "deu_Latn",
    "tam_Taml", "kan_Knda", "mal_Mlym", "ben_Beng", "mar_Deva",
]
CM_LANGS = ["en", "te", "hi", "tenglish", "hinglish"]

# name, kind, spec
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


def flores_sents() -> dict[str, list[str]]:
    d = {}
    for lg in LANGS:
        dev_p = FD / "dev" / f"{lg}.dev"
        dt_p = FD / "devtest" / f"{lg}.devtest"
        extra = ROOT / "data" / "flores_deu"
        if not dev_p.exists() and (extra / f"{lg}.dev").exists():
            dev_p = extra / f"{lg}.dev"
        if not dt_p.exists() and (extra / f"{lg}.devtest").exists():
            dt_p = extra / f"{lg}.devtest"
        dev = [l.rstrip("\n") for l in open(dev_p, encoding="utf-8")]
        dt = [l.rstrip("\n") for l in open(dt_p, encoding="utf-8")]
        d[lg] = dev + dt[200:]
    n = {len(v) for v in d.values()}
    assert len(n) == 1, n
    return d


def cm_sents() -> dict[str, list[str]]:
    payload = json.loads(CM.read_text(encoding="utf-8"))
    items = payload["items"]
    return {k: [it[k] for it in items] for k in CM_LANGS}


def safe_name(name: str) -> str:
    return name.replace(" ", "_").replace("/", "_")


def get_encoder(kind: str, spec: str):
    if kind == "tiktoken":
        import tiktoken
        enc = tiktoken.get_encoding(spec)
        return (lambda t: len(enc.encode(t))), enc.n_vocab
    if kind == "bytes":
        return (lambda t: len(t.encode("utf-8"))), None
    from transformers import AutoTokenizer
    tk = AutoTokenizer.from_pretrained(spec, trust_remote_code=False)
    return (lambda t: len(tk.encode(t, add_special_tokens=False))), len(tk)


def main() -> None:
    flores = flores_sents()
    cm = cm_sents()
    print(f"FLORES sentences per lang: {len(flores['eng_Latn'])}", flush=True)
    print(f"code-mixed items: {len(cm['en'])}", flush=True)
    status_path = OUT / "load_status.json"
    status = json.loads(status_path.read_text()) if status_path.exists() else {}
    for name, kind, spec in TOKENIZERS:
        fn = OUT / "counts" / f"{safe_name(name)}.json"
        if fn.exists():
            status[name] = status.get(name, "ok(cached)")
            print(name, "cached", flush=True)
            continue
        t0 = time.time()
        try:
            fnc, vocab = get_encoder(kind, spec)
            flores_counts = {lg: [fnc(s) for s in flores[lg]] for lg in LANGS}
            cm_counts = {lg: [fnc(s) for s in cm[lg]] for lg in CM_LANGS}
            rec = {
                "meta": {
                    "name": name, "kind": kind, "spec": spec, "vocab": vocab,
                    "flores_n": len(flores["eng_Latn"]), "code_mixed_n": len(cm["en"]),
                    "seconds": None,
                },
                "flores": flores_counts,
                "code_mixed": cm_counts,
            }
            rec["meta"]["seconds"] = round(time.time() - t0, 3)
            fn.write_text(json.dumps(rec), encoding="utf-8")
            status[name] = f"ok {rec['meta']['seconds']}s vocab={vocab}"
        except Exception as e:
            status[name] = "FAILED: " + repr(e)[:500]
            (OUT / "counts" / f"{safe_name(name)}.error.txt").write_text(
                traceback.format_exc(), encoding="utf-8"
            )
        print(name, status[name], flush=True)
        status_path.write_text(json.dumps(status, indent=2), encoding="utf-8")
    print("done", flush=True)


if __name__ == "__main__":
    main()
