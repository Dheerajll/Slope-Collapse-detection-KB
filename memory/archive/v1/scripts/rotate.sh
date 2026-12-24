#!/bin/sh
set -eu
cutoff=$(date -u -v-30d +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || date -u -d '30 days ago' +%Y-%m-%dT%H:%M:%SZ)
mkdir -p archive/records
for index in index/*.tsv; do
  [ -f "$index" ] || continue
  tmp="$index.tmp"; : > "$tmp"
  while IFS="$(printf '\t')" read -r id title status updated detail; do
    state=$(printf '%s' "$status" | tr '[:upper:]' '[:lower:]')
    case "$state" in closed|resolved|superseded|rejected)
      if [ "$updated" < "$cutoff" ]; then
        dest="archive/records/$detail"; mkdir -p "$(dirname "$dest")"; [ ! -f "$detail" ] || mv "$detail" "$dest"
        printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$title" "$status" "$updated" "$dest" >> archive/records.tsv
        continue
      fi;;
    esac
    printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$title" "$status" "$updated" "$detail" >> "$tmp"
  done < "$index"
  mv "$tmp" "$index"
done
