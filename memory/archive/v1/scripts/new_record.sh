#!/bin/sh
set -eu
[ "$#" -eq 2 ] || { echo 'usage: new_record.sh <type> <title>' >&2; exit 2; }
type=$1; title=$2
[ "${#title}" -le 100 ] || { echo 'title exceeds 100 characters' >&2; exit 2; }
case "$type" in decisions) prefix=D; template=templates/decision.md;; features) prefix=F; template=templates/feature.md;; questions) prefix=Q; template=templates/question.md;; research) prefix=R; template=templates/research.md;; outputs) prefix=OUT; template=templates/output.md;; *) echo 'unknown type' >&2; exit 2;; esac
index="index/$type.tsv"; [ -f "$index" ] || : > "$index"
last=$(awk -F '\t' -v p="$prefix-" '$1 ~ "^"p"[0-9]+$" {x=$1} END {print x}' "$index")
n=0; [ -z "$last" ] || n=$(printf '%s' "$last" | sed "s/^$prefix-//")
next=$(printf '%s-%03d' "$prefix" "$((10#$n + 1))")
detail="records/$type/$next.md"; mkdir -p "records/$type"; cp "$template" "$detail"
printf '%s\t%s\tproposed\t%s\t%s\n' "$next" "$title" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$detail" >> "$index"
printf '%s\n' "$next"
