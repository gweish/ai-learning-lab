# Conventions

How this repository works. These rules exist to keep the lab reproducible,
honest, and useful to future-me (and to anyone reading along).

## 1. Reproducibility is non-negotiable

Every code artifact must run from scratch on a clean machine. That means:

- A pinned dependency spec (`environment.yml` or `requirements.txt`) with
  specific versions — never floating "latest."
- A README with the exact setup and run commands.
- All random seeds set explicitly wherever randomness is involved.
- External data either bundled (if small) or downloaded by a script with a
  checksum (if large).

If it doesn't reproduce, it isn't done.

## 2. The write-up rule

No module is complete without a `README.md` in its directory containing eight
sections: what it teaches, prerequisites, the concepts, the code, the
experiment, **what was learned** (written by hand — this is the whole point),
open questions, and a glossary.

The "what was learned" section is the forcing function for real understanding.
It is always written by the learner, never generated.

## 3. Commit discipline

- **Never `git add .`** — always an explicit file list, so nothing sneaks in.
- The repo is organized by track and module:
  `tracks/track_N_name/module_NN_topic/`.
- Each module directory contains at minimum a `README.md` and a `code/` folder.
- Large files (`models/`, `data/`) are gitignored; anything over ~50 MB uses
  external storage or git-lfs.
- `.env` files are **always** gitignored. API keys never enter version control,
  not even temporarily.

## 4. Security hygiene

- Real secrets live in `.env`, loaded at runtime — never hardcoded.
- External downloads use HTTPS with certificate validation, and checksums where
  practical.
- No `eval()` on untrusted input; no `pickle.load()` on untrusted data — even in
  throwaway code, because habits compound.
- Networking defaults to localhost-only; ports are exposed only when explicitly
  intended.

## 5. Vocabulary first

New technical terms are **bolded** on first use and defined inline. Every module
ends with a glossary of the terms it introduced. Building precise language for
the subject is treated as a primary outcome, not a side effect.

## 6. Honesty over hype

When a technique is fragile, a benchmark is overfit, or a result doesn't
replicate, the write-up says so plainly. This is a learning record, not
marketing.

## 7. Floating-point comparisons

Compare floats with a tolerance check (e.g. `math.isclose()`), never `==`.
