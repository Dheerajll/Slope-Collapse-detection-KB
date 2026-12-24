#!/bin/sh
set -eu
[ "$#" -eq 2 ] || { echo 'usage: log.sh "<milestone>" "<summary>"' >&2; exit 2; }
milestone=$1; summary=$2
[ "${#summary}" -le 120 ] || { echo 'summary exceeds 120 characters' >&2; exit 2; }
log=logs/sessions.tsv
last=$(awk -F '\t' 'END {print $2}' "$log")
n=0; [ -z "$last" ] || n=$(printf '%s' "$last" | sed 's/^S-//')
next=$(printf 'S-%03d' "$((10#$n + 1))")
printf '%s\t%s\t%s\t-\t%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$next" "$milestone" "$summary" >> "$log"
