set -eu
python3 run.py > log.txt
python3 mechanism.py
python3 audit.py
sha256sum -c SHA256SUMS
