#!/usr/bin/env bash
set -euo pipefail
# Trusted checkout/toolchain; no project scripts executed. Args: package root, project, approved contract, report, [exceptions].
if [[ $# -lt 4 || $# -gt 5 ]]; then echo 'usage: token-gate.sh PACKAGE PROJECT CONTRACT REPORT [EXCEPTIONS]' >&2; exit 2; fi
package=$1; project=$2; contract=$3; report=$4
args=(check "$project" "$contract")
if [[ -n ${FI_TYPESCRIPT_NODE_PATH:-} ]]; then args+=(--node-path "$FI_TYPESCRIPT_NODE_PATH"); fi
if [[ $# -eq 5 ]]; then args+=(--exceptions "$5"); fi
# Use an output path outside the target project for audit. Preserve failing report and exit code.
python "$package/engine/fi.py" tokens "${args[@]}" > "$report"
