#!/bin/bash
# usage: evals/setup.sh <out-dir> <variant>   Creates a fresh repository for one run.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$1; VARIANT=$2
rm -rf "$OUT"; mkdir -p "$OUT"
cp -r "$HERE/fixture/." "$OUT/"
cp -r "$HERE/variants/$VARIANT/." "$OUT/"
cd "$OUT"
git init -q -b main
git -c user.name=eval -c user.email=eval@example.invalid add -A
git -c user.name=eval -c user.email=eval@example.invalid commit -q -m baseline
git tag baseline
