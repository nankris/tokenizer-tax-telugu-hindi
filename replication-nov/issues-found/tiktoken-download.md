# tiktoken encoding download hung

The first count job hung on a TLS connection to `openaipublic.blob.core.windows.net` (via 198.18.0.1:443) while tiktoken fetched `o200k_base`. I killed it, downloaded `o200k_base.tiktoken` and `cl100k_base.tiktoken` with curl (one of the two needed a retry), and placed them in `data/tiktoken-cache/` under tiktoken's SHA-1(url) cache keys. Subsequent counts use `TIKTOKEN_CACHE_DIR` and do not hit the network for those encodings.
