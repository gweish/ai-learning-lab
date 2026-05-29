# Hardware

The machine(s) this lab runs on, and what that means for the curriculum.

## Current fleet

| Machine | Role | Notes |
|---|---|---|
| **MacBook Pro 14" — M5 Max, 128 GB unified memory** | The one and only development machine. Daily driver for reading, writing, notebooks, training, inference, and local LLM work. | 128 GB of unified memory is excellent for ML on a laptop. Capable of real LLM inference up to roughly 70B-parameter models when quantized, without leaving the machine. |

## What this enables

For Tracks 0 through 4, this single machine is enough. Specifically:

- **Classical ML and most deep learning** run comfortably on the CPU and on
  Apple's GPU via the **MPS** (Metal Performance Shaders) backend.
- **Local LLM work** in Track 3 is a genuine strength here — quantized
  70B-class models are usable, which is enough to learn what local inference can
  and cannot do.

## Where the Mac has limits

Two honest ceilings, neither of which blocks the early curriculum:

- **Heavy from-scratch training** on large datasets will feel slower than on a
  dedicated GPU workstation. The pragmatic answer when this comes up is to rent
  cloud GPU time by the hour rather than buy hardware.
- **Frontier-scale inference at full precision** (trillion-parameter open-weights
  models) is out of reach locally. Quantized mid-size models are the comfortable
  ceiling.

## Deferred, not forgotten

**Track 5 (Physical AI & Robotics)** would require NVIDIA hardware not currently
owned — at minimum an edge device such as a Jetson, plus a Linux/NVIDIA machine
for simulation (Apple Silicon does not run those simulation toolchains).

This track is **deferred, not closed.** It gets revisited if and when one of
these becomes true:

1. Robotics becomes a committed interest rather than a curiosity, **and**
2. The supporting hardware enters the picture (or is rented/borrowed to trial it).

The future is open; this is a parked option with a clear re-entry condition, not
a decision against it.
