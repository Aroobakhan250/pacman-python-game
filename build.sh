#!/bin/bash
# Vercel build: pygame game ko pygbag se browser (WebAssembly) build mein convert karta hay
set -e
python3 -m venv .venv
. .venv/bin/activate
pip install pygbag
rm -rf game public
mkdir game
cp *.py *.txt *.ttf *.png game/
rm -f game/test_pathfinding.py game/junk.py
mv game/run.py game/main.py
python -m pygbag --build game
mv game/build/web public
