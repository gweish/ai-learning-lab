#!/usr/bin/env python3
"""
llm_smoke_test.py — prove the local LLM stack works, end to end.

WHAT THIS DOES
    Sends a single prompt to a model running locally under Ollama, prints the
    model's reply, and reports how long it took. That's it. This is a "smoke
    test" — the goal is not a smart answer, it's proof that the plumbing works:
        your prompt -> Ollama (the runtime) -> the model -> a reply -> back to you.

THE THREE-LAYER PICTURE (Project Instructions §12.4)
    Layer 1 — the MODEL (weights):     llama3.2:3b  (the file full of numbers)
    Layer 2 — the RUNTIME (engine):    Ollama       (loads the model, serves an API)
    Layer 3 — the FRONTEND (client):   THIS SCRIPT  (sends a prompt to the API)
    The brand on Layer 3 does not change which model runs at Layer 1.

PREREQUISITES
    - Ollama installed and its menu-bar service running.
    - The model pulled:   ollama pull llama3.2:3b
    - The module conda env active:   conda activate ai-learning-lab-module-0-1

HOW TO RUN
    python code/llm_smoke_test.py
    python code/llm_smoke_test.py --prompt "Explain a context window in one sentence."

SECURITY NOTE
    This talks ONLY to localhost:11434 (your own machine). Nothing leaves the
    Mac. No API keys are involved because the local model needs none.
"""

import argparse
import time

import requests

# The local Ollama HTTP server. Localhost only — never expose this port.
OLLAMA_URL = "http://localhost:11434/api/generate"

# The model to smoke-test. Small (~2 GB), fast on an M5 Max, fine for a plumbing
# check. We are testing the pipe, not asking for brilliance.
DEFAULT_MODEL = "llama3.2:3b"
DEFAULT_PROMPT = "Explain tokenization in one paragraph."


def run_prompt(model: str, prompt: str) -> None:
    """Send one prompt to Ollama, print the reply and the wall-clock latency."""
    payload = {
        "model": model,
        "prompt": prompt,
        # stream=False => wait for the full answer and return it in one JSON
        # response. Simpler to read than streamed token-by-token output, which
        # is a Track 3 topic.
        "stream": False,
    }

    print(f"Model  (Layer 1): {model}")
    print(f"Prompt           : {prompt}\n")

    start = time.perf_counter()
    try:
        # A generous timeout: the first call after a cold start can be slow while
        # the model loads into memory.
        resp = requests.post(OLLAMA_URL, json=payload, timeout=120)
        resp.raise_for_status()
    except requests.exceptions.ConnectionError:
        print("ERROR: could not reach Ollama at localhost:11434.")
        print("       Is the Ollama menu-bar app running? Check with:")
        print("       curl -s http://localhost:11434/api/version")
        return
    except requests.exceptions.HTTPError as exc:
        print(f"ERROR: Ollama returned an HTTP error: {exc}")
        print("       If it's a 404, the model may not be pulled yet:")
        print(f"       ollama pull {model}")
        return
    elapsed = time.perf_counter() - start

    reply = resp.json().get("response", "(no 'response' field in reply)")
    print("Reply:")
    print(reply.strip())
    print(f"\nLatency: {elapsed:.2f} seconds")


def main() -> None:
    parser = argparse.ArgumentParser(description="Smoke-test a local Ollama model.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Ollama model tag.")
    parser.add_argument("--prompt", default=DEFAULT_PROMPT, help="Prompt to send.")
    args = parser.parse_args()
    run_prompt(args.model, args.prompt)


if __name__ == "__main__":
    main()
