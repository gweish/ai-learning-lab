#!/usr/bin/env bash
# ============================================================================
# verify_tools.sh — one-shot health check of the Module 0.1 toolchain.
# ----------------------------------------------------------------------------
# WHAT IT DOES
#   Checks that every tool this module installs is present (and, where it's
#   cheap to do so, at a sane version). Prints a green check or a red cross per
#   item, then a summary.
#
# IDEMPOTENT BY DESIGN (Project Instructions §4.8)
#   This script only READS state — it never installs, configures, or changes
#   anything. Running it once, twice, or a hundred times produces the same
#   result and has no side effects. That is what "idempotent" means here.
#
# HOW TO RUN
#   bash checks/verify_tools.sh
#
# EXIT CODE
#   0 if every check passed, 1 if any check failed — so it can be used in CI or
#   chained with && later.
# ============================================================================

# Color codes (fall back to plain text if the terminal doesn't support color).
if [ -t 1 ]; then
  GREEN="\033[0;32m"; RED="\033[0;31m"; RESET="\033[0m"
else
  GREEN=""; RED=""; RESET=""
fi

pass_count=0
fail_count=0

# ok / no — print a labeled result line and tally it.
ok()  { printf "  ${GREEN}\xE2\x9C\x93${RESET} %s\n" "$1"; pass_count=$((pass_count + 1)); }
no()  { printf "  ${RED}\xE2\x9C\x97${RESET} %s\n" "$1"; fail_count=$((fail_count + 1)); }

# check_cmd <command> <human label> — pass if the command exists on PATH.
check_cmd() {
  if command -v "$1" >/dev/null 2>&1; then
    ok "$2 ($(command -v "$1"))"
  else
    no "$2 — not found on PATH"
  fi
}

echo "============================================================"
echo "  Module 0.1 — Tool Verification"
echo "============================================================"

echo ""
echo "Architecture"
if [ "$(uname -m)" = "arm64" ]; then
  ok "CPU architecture is arm64"
else
  no "CPU architecture is $(uname -m) (expected arm64)"
fi

echo ""
echo "Command-line tools"
check_cmd brew  "Homebrew"
check_cmd conda "conda (Miniforge)"
check_cmd uv    "uv"
check_cmd git   "git"
check_cmd code  "VS Code CLI"
check_cmd ollama "Ollama CLI"

echo ""
echo "Homebrew prefix (Apple Silicon expects /opt/homebrew)"
if command -v brew >/dev/null 2>&1; then
  prefix="$(brew --prefix)"
  if [ "$prefix" = "/opt/homebrew" ]; then
    ok "brew --prefix is /opt/homebrew"
  else
    no "brew --prefix is $prefix (expected /opt/homebrew on Apple Silicon)"
  fi
else
  no "brew not installed — cannot check prefix"
fi

echo ""
echo "conda-forge is the priority channel"
if command -v conda >/dev/null 2>&1; then
  # The FIRST channel listed is the one conda prefers.
  first_channel="$(conda config --show channels 2>/dev/null | grep -E '^\s*-' | head -n1 | tr -d ' -')"
  if [ "$first_channel" = "conda-forge" ]; then
    ok "conda-forge is the first channel"
  else
    no "first channel is '${first_channel:-unknown}' (expected conda-forge)"
  fi
else
  no "conda not installed — cannot check channels"
fi

echo ""
echo "Git identity is configured"
git_name="$(git config --global user.name)"
git_email="$(git config --global user.email)"
if [ -n "$git_name" ] && [ -n "$git_email" ]; then
  ok "git identity set ($git_name <$git_email>)"
else
  no "git user.name and/or user.email not set globally"
fi

echo ""
echo "GitHub SSH authentication"
# `ssh -T git@github.com` exits 1 even on SUCCESS (GitHub provides no shell),
# so we match on the success message in stderr rather than the exit code.
ssh_out="$(ssh -o StrictHostKeyChecking=accept-new -T git@github.com 2>&1)"
if echo "$ssh_out" | grep -q "successfully authenticated"; then
  ok "SSH to GitHub authenticates"
else
  no "SSH to GitHub did not authenticate (run: ssh -T git@github.com)"
fi

echo ""
echo "Ollama service is reachable"
if curl -s --max-time 3 http://localhost:11434/api/version >/dev/null 2>&1; then
  ok "Ollama responding on localhost:11434"
else
  no "Ollama not reachable (start the menu-bar app)"
fi

echo ""
echo "============================================================"
printf "  Passed: %d   Failed: %d\n" "$pass_count" "$fail_count"
echo "============================================================"

# Non-zero exit if anything failed, so this is CI-friendly later.
[ "$fail_count" -eq 0 ]
