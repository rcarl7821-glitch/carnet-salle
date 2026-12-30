#!/usr/bin/env python3
"""Génère papa/index.html à partir de index.html (même appli, profil de papa).
À relancer après chaque modification de index.html :  python3 outils/build-papa.py"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')
extra = [
    {"id": "velo-salle", "name": "Vélo de salle", "mu": "Cardio", "eq": "X", "mode": "v"},
    {"id": "marche-tapis", "name": "Marche sur tapis", "mu": "Cardio", "eq": "X", "mode": "v"},
    {"id": "tractions-australiennes-poignees", "name": "Tractions australiennes (poignées à la corde)", "mu": "Dos", "eq": "P", "mode": "b"},
    {"id": "tractions-aidees", "name": "Tractions aidées", "mu": "Dos", "eq": "M", "mode": "a"},
    {"id": "abdos", "name": "Abdos", "mu": "Abdos", "eq": "P", "mode": "b"},
    {"id": "tennis", "name": "Tennis", "mu": "Sport", "eq": "X", "mode": "s"},
    {"id": "velo-exterieur", "name": "Vélo (extérieur)", "mu": "Sport", "eq": "X", "mode": "s"},
]
mine = ["velo-salle", "developpe-incline", "abdos", "pompes", "tractions-australiennes-poignees", "tractions-aidees", "marche-tapis", "tennis", "velo-exterieur"]
old = "const PROFILE={key:'carnet-salle.v1',file:'carnet-salle',mine:null,extra:[]};"
assert src.count(old) == 1
new = "const PROFILE={key:'carnet-papa.v1',file:'carnet-papa',mine:%s,extra:%s};" % (
    json.dumps(mine, ensure_ascii=False), json.dumps(extra, ensure_ascii=False))
out = src.replace(old, new).replace('href="icons/', 'href="../icons/').replace('url(fonts/', 'url(../fonts/')
(root / 'papa' / 'index.html').write_text(out, encoding='utf-8')
print('papa/index.html généré')
