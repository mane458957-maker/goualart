# Démos vague ESPAGNE du 03/12/2026 (générateur générique gen.py, lang es)
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen import build
for P in json.load(open(os.path.join(os.path.dirname(__file__), 'prospects_2026_12_03_es.json'))):
    build(P)
