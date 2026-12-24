#!/bin/sh
set -eu
[ "$#" -eq 3 ] || { echo 'usage: set_status.sh <type> <ID> <status>' >&2; exit 2; }
type=$1; id=$2; status=$3; index="index/$type.tsv"
[ -f "$index" ] || { echo 'index not found' >&2; exit 1; }
awk -F '\t' -v OFS='\t' -v id="$id" -v s="$status" -v ts="$(date -u +%Y-%m-%dT%H:%M:%SZ)" 'BEGIN{found=0} $1==id {$3=s;$4=ts;found=1} {print} END{if(!found)exit 3}' "$index" > "$index.tmp" && mv "$index.tmp" "$index"
