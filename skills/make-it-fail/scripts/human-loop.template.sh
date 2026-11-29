#!/usr/bin/env bash
# Human-run reproduction loop, for bugs only a person can trigger.
#
# Copy this file, replace the steps between the markers, then run:
#   bash human-loop.sh
# The agent starts the script and reads the final block.
# The person follows the numbered prompts in the terminal.
#
# Helpers:
#   do_step "<instruction>"   show one instruction and wait for Enter
#   ask NAME "<question>"     show one question and store the typed reply in NAME
#
# Every reply is printed in the final block. Never ask for passwords, tokens,
# or one-time codes. Keep signing in as a do_step.

set -euo pipefail

RUN_ID="$(date +%Y%m%dT%H%M%S)"
STEP_NO=0
ASKED=()

do_step() {
  STEP_NO=$((STEP_NO + 1))
  printf '\n[%d %s] %s\n' "$STEP_NO" "$(date +%H:%M:%S)" "$1"
  read -r -p "    Press Enter when done. " _
}

ask() {
  local name="$1" question="$2" reply
  STEP_NO=$((STEP_NO + 1))
  printf '\n[%d %s] %s\n' "$STEP_NO" "$(date +%H:%M:%S)" "$question"
  read -r -p "    > " reply
  printf -v "$name" '%s' "$reply"
  ASKED+=("$name")
}

# ---- replace from here --------------------------------------------------

do_step "Start the app the way you normally do and sign in."
ask SAW_BUG "Press Export once. Did the bug happen? (yes/no)"
ask SYMPTOM "Copy the exact error text, or type none."
ask SEEN_AT "Type the clock time when you saw it (HH:MM:SS)."

# ---- replace up to here -------------------------------------------------

printf '\n=== human-loop result %s ===\n' "$RUN_ID"
for name in ${ASKED[@]+"${ASKED[@]}"}; do
  printf '%s=%s\n' "$name" "${!name}"
done
