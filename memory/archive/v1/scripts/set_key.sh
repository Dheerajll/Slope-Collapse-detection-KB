#!/bin/sh
set -eu
[ "$#" -eq 2 ] || { echo 'usage: set_key.sh <key> <value; empty clears value>' >&2; exit 2; }
key=$1; value=$2
case "$key" in phase|current_task|blocker|next_action|last_milestone) ;; *) echo 'unknown state key' >&2; exit 2;; esac
awk -F: -v key="$key" -v value="$value" 'BEGIN{found=0} {k=$1; sub(/^[[:space:]]+/,"",k); sub(/[[:space:]]+$/, "", k); if(k==key){print key ": " value; found=1} else print} END{if(!found)exit 3}' state.kv > state.kv.tmp && mv state.kv.tmp state.kv
