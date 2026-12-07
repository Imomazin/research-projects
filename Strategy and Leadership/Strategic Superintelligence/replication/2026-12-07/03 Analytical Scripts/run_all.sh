#!/usr/bin/env bash
# Usage: bash run_all.sh "<path to Strategic Superintelligence/datasets at commit 08a16c6>" <output dir> <figure dir>
set -euo pipefail
D="$1"; OUT="$2"; FIG="$3"
python ssi-final-analysis.py "$D" "$OUT"
python ssi-mechanisms.py "$D" "$OUT"
python ssi-revision-analysis.py "$D" "$OUT"
python ssi-validation-analysis.py "$D" "$OUT"
python ssi-final-tables.py "$OUT" "$OUT/tables.json"
python ssi-final-figures.py "$OUT" "$FIG"
