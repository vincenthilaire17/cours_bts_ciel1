# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, os.path.abspath("scratch"))
import generate_preview as gp
import re
from html.parser import HTMLParser

ex2_q = gp.build_svg_ex2_q()
ex2_corr = gp.build_svg_ex2_corr()
ex3_q = gp.build_svg_ex3_q()
ex3_corr = gp.build_svg_ex3_corr()

with open("synthese_tp5_commande_puissance.html", "r", encoding="utf-8") as f:
    content = f.read()

# Pattern 1: Exercise 2 Question SVG
pattern_ex2_q = re.compile(
    r'(<!-- Schéma électrique à annoter par l\'élève -->\s*<div style="margin:10px 0; text-align:center;">\s*)<svg viewBox="0 0 650 250"[^>]*aria-label="Schéma Exercice 2 non annoté".*?</svg>(\s*<div class="caption">Schéma 2 — Montage de commutation NPN)',
    re.DOTALL
)

# Pattern 2: Exercise 2 Solution SVG
pattern_ex2_corr = re.compile(
    r'(<summary>👁️ Afficher la correction de l\'Exercice 2</summary>\s*<div class="sol-body">\s*<div style="margin:8px 0; text-align:center;">\s*)<svg viewBox="0 0 650 250"[^>]*aria-label="Schéma Exercice 2 annoté".*?</svg>(\s*<div class="caption">Correction Schéma 2)',
    re.DOTALL
)

# Pattern 3: Exercise 3 Question SVG
pattern_ex3_q = re.compile(
    r'(<!-- Schéma électrique à annoter par l\'élève -->\s*<div style="margin:10px 0; text-align:center;">\s*)<svg viewBox="0 0 650 250"[^>]*aria-label="Schéma Exercice 3 non annoté".*?</svg>(\s*<div class="caption">Schéma 3 — Circuit driver de relais NPN)',
    re.DOTALL
)

# Pattern 4: Exercise 3 Solution SVG
pattern_ex3_corr = re.compile(
    r'(<summary>👁️ Afficher la correction de l\'Exercice 3</summary>\s*<div class="sol-body">\s*<div style="margin:8px 0; text-align:center;">\s*)<svg viewBox="0 0 650 250"[^>]*aria-label="Schéma Exercice 3 annoté".*?</svg>(\s*<div class="caption">Correction Schéma 3)',
    re.DOTALL
)

assert pattern_ex2_q.search(content), "Pattern Ex2 Q not found!"
assert pattern_ex2_corr.search(content), "Pattern Ex2 Corr not found!"
assert pattern_ex3_q.search(content), "Pattern Ex3 Q not found!"
assert pattern_ex3_corr.search(content), "Pattern Ex3 Corr not found!"

# Indent function
def indent_svg(svg_str, indent="      "):
    lines = svg_str.strip().splitlines()
    return "\n".join(indent + line if line.strip() else "" for line in lines)

content = pattern_ex2_q.sub(r'\g<1>' + indent_svg(ex2_q) + r'\g<2>', content)
content = pattern_ex2_corr.sub(r'\g<1>' + indent_svg(ex2_corr, "          ") + r'\g<2>', content)
content = pattern_ex3_q.sub(r'\g<1>' + indent_svg(ex3_q) + r'\g<2>', content)
content = pattern_ex3_corr.sub(r'\g<1>' + indent_svg(ex3_corr, "          ") + r'\g<2>', content)

# Validate HTML
parser = HTMLParser()
parser.feed(content)
print("HTML parsed with 0 errors!")

# Check for unescaped LaTeX $
dollars = [i for i, c in enumerate(content) if c == '$']
print(f"Total '$' characters in file: {len(dollars)}")
assert len(dollars) == 0, f"Found {len(dollars)} raw '$' symbols!"

# Save
with open("synthese_tp5_commande_puissance.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Successfully updated synthese_tp5_commande_puissance.html!")
