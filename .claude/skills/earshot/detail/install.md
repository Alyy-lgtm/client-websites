# Install detail

## Extras

Install with the extras in brackets, several at once: `earshot[listen,mcp]`.

| extra | brings | for |
|---|---|---|
| `mcp` | the MCP SDK | `earshot mcp`, the MCP server and the plugin |
| `listen` | torch, transformers, librosa; the two listening models (about 1.1 GB to download, about 2.2 GB on disk) download on first use | `describe`, `match`, `rank`, `find`, `compare`, `ab`, `realness`, `timeline`, `critique`, `profile`, `make --listen`, the ears of `build` |
| `measure` | librosa | `measure` and `find` without the models |
| `images` | matplotlib, pillow | `sheet`, `gallery`, frames of a video, plots |
| `llm` | requests | the optional Gemini critique (`earshot llm`, your own API key) |
| `all` | every extra above | |

A call that needs an extra that is not installed stops with one sentence that names the missing package and the `pip install` command that adds it; `earshot doctor` lists what is installed. torch from the default index is large on Linux (it brings CUDA); the CPU build is smaller:

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu    # before the listen extra, optional
pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch     # downloads the listening models now (about 1.1 GB; 2.2 GB on disk), not on first use
```

As a uv tool, with the extras in the brackets (uv takes torch from the CPU index); update with `uv tool upgrade earshot`:

```bash
uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"
```

To work on earshot itself, install from a clone:

```bash
git clone https://github.com/Leonxlnx/earshot && cd earshot
python -m venv .venv
.venv/bin/python -m pip install torch --index-url https://download.pytorch.org/whl/cpu   # Windows: .venv/Scripts/python
.venv/bin/python -m pip install -e ".[all,dev]"
.venv/bin/python -m earshot doctor --load
```

## The listening models

The first listening call downloads two open models (about 1.1 GB to download, about 2.2 GB on disk) into `.cache/hf` inside a clone, `~/.cache/earshot/hf` otherwise (or `EARSHOT_HOME`), each at a pinned revision with safetensors weights: CLAP `laion/larger_clap_general` @ `16c8cc3` (text-audio embeddings) and the AudioSet tagger `MIT/ast-finetuned-audioset-10-10-0.4593` @ `f826b80`. After that earshot loads them from that cache only and never contacts the Hub; a damaged cache is an error that names the folder, not a silent new download. A cache made before 0.2.1 holds CLAP's revision `ada0c23` as a pickle; earshot still loads it, never downloads it, and `earshot doctor --fetch` replaces it with the pinned safetensors (776 MB).

## Offline

`EARSHOT_OFFLINE=1`, `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` all mean the same to earshot: it never downloads, and a model missing from the cache is an error that says so. earshot never sets or clears them.

## Settings (environment variables)

- `EARSHOT_THREADS` — torch CPU threads, default min(4, cores/2); the CLI and the MCP server hold numpy and scipy's OpenBLAS to it too, unless `OPENBLAS_NUM_THREADS` is set.
- `EARSHOT_HOME` — the cache root.
- `EARSHOT_PRECISION` — `bf16` by default, used only on CPUs with native bf16 such as AVX512-BF16 or AMX, fp32 everywhere else; `fp32` forces fp32.
- `EARSHOT_CLAP` / `EARSHOT_AST` — another Hub model id, or a local model folder with `config.json` and `model.safetensors`, loaded from disk as it is.
- `EARSHOT_CLAP_REVISION` / `EARSHOT_AST_REVISION` — another Hub revision; safetensors weights only.

`earshot doctor` reports the revisions and what the cache holds; `--load` also what loads.
