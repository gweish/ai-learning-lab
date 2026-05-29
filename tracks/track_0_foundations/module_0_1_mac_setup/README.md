# Module 0.1 — Mac Environment Audit + Repo Bootstrap

> Track 0 (Foundations) · Module 0.1 · First module of the lab

---

## 1. What this module teaches

How to audit, clean, and reproducibly configure a Mac (Apple Silicon) as an
ML development workstation — and how to bootstrap the project's GitHub repo with
a disciplined first commit. By the end, you can state what is on your Mac, why
each tool is there, and how to rebuild the whole setup from scratch.

## 2. Prerequisites

- A Mac running Apple Silicon (this lab targets an M5 Max, 128 GB).
- Admin (`sudo`) access on the machine.
- A GitHub account with admin access (create one at https://github.com/signup if
  needed).
- ~30 GB free disk space.
- No prior modules required — this is the first.

## 3. The concepts

This module introduces a lot of foundational vocabulary. Each term is defined in
the **Glossary** (§8); the highlights:

- **CPU architecture** — your Mac is **arm64** (Apple Silicon), not **x86_64**
  (Intel). This determines which pre-compiled packages will run. Think of it as
  an electrical-outlet standard: a plug built for one won't fit the other.
- **Package vs. environment management** — **Homebrew** installs system-wide
  command-line tools; **conda** (via **Miniforge**) manages isolated Python
  environments; **uv** is a fast modern tool for general (non-ML) Python work.
  They have different jobs and coexist.
- **Why conda-forge on Apple Silicon** — arm64 pre-compiled packages
  (**wheels**) for scientific Python are far better covered on the **conda-forge**
  channel than on the default Anaconda channel. That's the practical reason
  Miniforge is the right installer here.
- **VS Code + Jupyter** — a **notebook** (`.ipynb`) is the document on disk; the
  **kernel** is the Python process that runs its code. VS Code integrates both so
  you stay in one tool.
- **Git identity + SSH** — commits carry your name/email; an **SSH key pair**
  authenticates you to GitHub. The public half goes on GitHub; the private half
  never leaves the Mac.
- **The three-layer model for local AI** — Layer 1 is the **model** (weights),
  Layer 2 is the **runtime** (Ollama), Layer 3 is the **frontend** (the client
  you type into). The brand on Layer 3 does not change which model runs at
  Layer 1. You feel this directly in the experiment.
- **The reproducibility invariant** — pinned versions in `environment.yml`,
  documented setup, deterministic re-runs. The whole point is that future-you can
  rebuild this on a clean machine.

## 4. The code

| File | What it does |
|---|---|
| [`environment.yml`](environment.yml) | Pinned conda environment spec for this module. Recreate with `conda env create -f environment.yml`. |
| [`code/inventory.py`](code/inventory.py) | Prints a full snapshot of the machine and toolchain. Includes a `# TODO (operator)` slot for your custom check (Experiment, Part A). |
| [`code/llm_smoke_test.py`](code/llm_smoke_test.py) | Sends one prompt to a local Ollama model and reports the reply + latency. Proves the local LLM stack works. |
| [`checks/verify_tools.sh`](checks/verify_tools.sh) | Idempotent green/red health check of every tool this module installs. |

### How to run

```bash
# 1. Recreate and activate the environment
cd ~/Projects/ai-learning-lab/tracks/track_0_foundations/module_0_1_mac_setup
conda env create -f environment.yml
conda activate ai-learning-lab-module-0-1

# 2. Audit the machine
python code/inventory.py

# 3. Health-check the toolchain (safe to run repeatedly)
bash checks/verify_tools.sh

# 4. Smoke-test the local LLM (Ollama menu-bar app must be running)
ollama pull llama3.2:3b
python code/llm_smoke_test.py
```

## 5. The experiment

Three parts — all done by you, at the keyboard:

- **Part A — Extend `inventory.py`.** Add at least one new check of your own in
  the `# TODO (operator)` section, with a comment explaining *why* you chose it
  (what would break if that thing were wrong?).
- **Part B — LLM comparison.** Send the *same* prompt to (1) local
  `llama3.2:3b` via Ollama and (2) Claude (claude.ai or the API). Then write the
  one-paragraph comparison below covering latency, quality, and friction.
- **Part C — "What I learned."** Write §7 yourself (see the note there).

### Part B — My LLM comparison

<!-- OPERATOR WRITES THIS. One paragraph. Cover: rough latency of each, what was
     better/worse about each answer, and how much friction it took to get the
     answer from each. This is your observation, not a generated one. -->

_(to be written by the operator after running both)_

## 6. Open questions / things to revisit

<!-- Optional but encouraged: anything you want to come back to. Seed ideas: -->
- Commit signing (GPG or SSH-based) was deliberately deferred — revisit in a
  later Track 0 module.
- When exactly is `uv` preferable to conda in day-to-day work? (You'll build
  intuition as Track 0 continues.)

## 7. What I learned

<!-- ============================================================ -->
<!-- OPERATOR WRITES THIS SECTION. It is not optional and it is   -->
<!-- not delegable. List at least THREE things you did not know   -->
<!-- before this module. Even a few sentences each is enough.     -->
<!-- This is the forcing function for real understanding          -->
<!-- (Conventions §2 / Project Instructions §4.11.6).             -->
<!-- ============================================================ -->

_(to be written by the operator)_

## 8. Glossary

| Term | Definition |
|---|---|
| **CPU architecture** | The CPU's low-level instruction set. Determines which compiled binaries can run. |
| **arm64** | The architecture of Apple Silicon chips (M-series). |
| **x86_64** | The architecture of Intel/AMD chips; the older Mac standard. |
| **wheel** (`.whl`) | A pre-compiled Python package — installs without needing a local compiler. |
| **source distribution** (`sdist`) | A Python package shipped as source code; requires a compiler to install. |
| **package manager** | A tool that installs and updates software. Here: Homebrew for system tools. |
| **Homebrew** | The de-facto macOS package manager. On Apple Silicon it lives at `/opt/homebrew`. |
| **environment manager** | A tool that creates isolated sets of packages so projects don't collide. |
| **conda** | An environment + package manager popular in data science. |
| **conda channel** | A source conda downloads packages from. Order matters; the first listed wins. |
| **conda-forge** | A community channel with excellent arm64 coverage for scientific packages. |
| **Miniforge** | A minimal conda installer pre-configured to use conda-forge — the right choice on Apple Silicon. |
| **conda environment** | An isolated environment managed by conda; can include non-Python dependencies. |
| **virtual environment** | A lightweight isolated Python environment (e.g. created by `uv` or `venv`); Python packages only. |
| **uv** | A fast, modern Python package/environment manager (written in Rust); best for non-ML Python work. |
| **notebook** (`.ipynb`) | A document (stored as JSON) mixing code, output, and prose. |
| **kernel** | The live process that executes a notebook's code. The notebook is the document; the kernel is the engine. |
| **MPS** | Apple's Metal Performance Shaders — the GPU backend PyTorch uses on Apple Silicon (the Mac equivalent of CUDA). |
| **MLX** | Apple's native ML framework, tuned for unified memory on Apple Silicon. |
| **Ollama** | A local inference engine (Layer 2) that loads models and serves them over a localhost API. |
| **Layer 1 (model)** | The weights — the file of numbers that *is* the model (e.g. `llama3.2:3b`). |
| **Layer 2 (runtime)** | The engine that loads the model and exposes an API (e.g. Ollama). |
| **Layer 3 (frontend)** | The client you interact with, which calls Layer 2's API (e.g. a script, Claude Code, a chat UI). |
| **SSH key pair** | An asymmetric cryptography pair: a public key (shareable) and a private key (secret). |
| **ssh-agent** | A background helper that holds your decrypted private key so you don't retype the passphrase constantly. |
| **token** | The basic unit of text an LLM processes — usually a word fragment, not always a whole word. |
| **tokenization** | The process of converting text into tokens. |
| **context window** | The maximum number of tokens a model can consider at once. |
| **reproducibility invariant** | The rule that all code must run from scratch on a clean machine (pinned versions, set seeds, documented setup). |
| **idempotent** | An operation safe to run repeatedly with the same result and no extra side effects (e.g. `verify_tools.sh`). |

<!-- Operator: reword any definition above that doesn't match how YOU would say it.
     The glossary is yours to make precise. -->
