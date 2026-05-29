# AI Learning Lab

A personal, curriculum-driven laboratory for learning AI/ML from fundamentals to
advanced practice — where every concept is anchored in working code that runs on
real hardware, and every module produces a written explanation that proves
understanding, not just completion.

This is not a single shipping product. It is a structured environment for
learning in public: each module ships runnable code, a verifiable result, and a
short write-up of what was actually learned.

## Why this exists

The goal is practitioner-level mastery — the ability to stand up an arbitrary AI
workload (training, fine-tuning, inference, deployment) on appropriate hardware,
read a recent paper and reproduce its core technique, make informed buy-vs-skip
decisions about new tools, and teach the material to someone else. The forcing
function for "teach it to someone else" is that every module ends with an
explanation written by hand, not generated.

## Curriculum

The work is organized into **tracks** rather than linear phases, because real
learning interleaves — tracks get picked up, paused, and resumed as interest and
need dictate.

| Track | Focus |
|---|---|
| **0 — Foundations** | macOS dev environment, shell, Python, git/GitHub, environments, security hygiene. Prerequisite for everything. |
| **1 — Classical ML** | NumPy, pandas, scikit-learn. Regression, classification, clustering, model evaluation. |
| **2 — Deep Learning** | PyTorch. MLPs → CNNs → RNNs → Transformers. Backprop from first principles. |
| **2.5 — LLMs as Systems** | Tokenization, context windows, the model/runtime/frontend mental model. |
| **3 — LLMs & Generative AI** | Fine-tuning, quantization, inference engines, agentic applications. |
| **4 — MLOps & Deployment** | Containers, CI/CD for ML, model registries, monitoring. |
| **5 — Physical AI & Robotics** | *Deferred.* Simulation, ROS 2, edge deployment. Revisited if/when the hardware and interest align. |
| **6 — Research Literacy** | Reading and reproducing papers; honest benchmark interpretation. Runs continuously. |

## Status

**Track 0 — Foundations: in progress.**
Module 0.1 (Mac environment audit + repo bootstrap) is the first module.

Everything else is planned and not yet started. This README will track progress
as modules complete.

## Repository structure

```
ai-learning-lab/
├── README.md            # you are here
├── LICENSE              # MIT
├── CONVENTIONS.md       # how this project works (commit discipline, reproducibility, write-up rule)
├── HARDWARE.md          # the machine(s) this lab runs on
├── shared/              # cross-track utility code (grows over time)
└── tracks/
    └── track_0_foundations/
        ├── README.md                  # track overview + module index
        └── module_0_1_mac_setup/      # first module
            ├── README.md              # the module write-up
            ├── environment.yml        # pinned conda environment
            ├── code/                  # runnable examples
            └── checks/                # diagnostic scripts
```

## How to navigate

Start with [`CONVENTIONS.md`](CONVENTIONS.md) to understand the working rules,
then browse the track you care about under [`tracks/`](tracks/). Each track has
its own README indexing its modules; each module has a README that teaches the
concept, links its code, and records what was learned.

## Reproducibility

Every code artifact here is designed to run from a clean machine: pinned
dependency versions, explicit random seeds, and setup commands documented in the
relevant README. If something here doesn't reproduce, that's a bug.

## License

MIT — see [`LICENSE`](LICENSE).

## Contact

GitHub: [@\<github-username\>](https://github.com/<github-username>)
