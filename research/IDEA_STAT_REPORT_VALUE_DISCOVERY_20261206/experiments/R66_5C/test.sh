set -eu
python outcomes.py
python compare.py "$1" largest > summary.txt
python compare.py "$1" random >> summary.txt
python pairs.py >> summary.txt
