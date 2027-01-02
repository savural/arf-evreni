#!/bin/sh
# Mac'te ikinci işçi: sondan başlar, internet istemez, pildeyken bekler.
# İlk kurulum (bir kez, internetle): ./mac.sh kur     Sonra: ./mac.sh
set -e
cd "$(dirname "$0")/.."
if [ "$1" = kur ]; then
  python3 -m venv .venv
  exec .venv/bin/pip install "numpy>=1.26"
fi
# taskpolicy -b: macOS işi arka plan önceliğiyle çalıştırır
exec taskpolicy -b .venv/bin/python isci.py calis --ad B --tersten --pay 0.8 "$@"
