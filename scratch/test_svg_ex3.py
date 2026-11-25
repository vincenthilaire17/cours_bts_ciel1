import xml.etree.ElementTree as ET

# Redesign of all 4 SVGs:
# 1. svg_ex2_q (Exercise 2 Question)
# 2. svg_ex2_corr (Exercise 2 Solution)
# 3. svg_ex3_q (Exercise 3 Question)
# 4. svg_ex3_corr (Exercise 3 Solution)

# Dimensions: 650 x 250

svg_ex3_q = """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 3 non annoté" style="max-width:650px; width:100%; height:auto;">
  <rect width="650" height="250" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="270" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="150" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">COMMANDE LOGIQUE (3,3 V)</text>

  <!-- Boîtier MCU (Pico / Arduino) -->
  <rect x="25" y="55" width="75" height="95" rx="5" fill="#0f172a"/>
  <text x="52" y="80" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">MCU</text>
  <circle cx="100" cy="75" r="3.5" fill="#fde047"/>
  <text x="92" y="69" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">3,3 V</text>
  <circle cx="100" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="92" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

  <!-- Ligne vers RB -->
  <line x1="100" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
  <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#1e293b">R_B à calc.</text>
  <line x1="205" y1="75" x2="265" y2="75" stroke="#1e293b" stroke-width="2"/>

  <!-- Zone Bobine Relais -->
  <rect x="295" y="15" width="340" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
  <text x="465" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">COMMUTATION BOBINE (5 V)</text>

  <!-- Transistor NPN (2N3904) -->
  <circle cx="285" cy="115" r="24" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>
  <line x1="275" y1="100" x2="275" y2="130" stroke="#1e293b" stroke-width="3"/>
  <!-- Base B -->
  <line x1="265" y1="75" x2="265" y2="115" stroke="#1e293b" stroke-width="2"/>
  <line x1="265" y1="115" x2="275" y2="115" stroke="#1e293b" stroke-width="2"/>
  <!-- Collecteur C -->
  <line x1="275" y1="107" x2="295" y2="92" stroke="#1e293b" stroke-width="2"/>
  <line x1="295" y1="92" x2="295" y2="80" stroke="#1e293b" stroke-width="2"/>
  <!-- Emetteur E -->
  <line x1="275" y1="123" x2="295" y2="138" stroke="#1e293b" stroke-width="2"/>
  <polygon points="295,138 285,135 290,128" fill="#1e293b"/>
  <line x1="295" y1="138" x2="295" y2="195" stroke="#15803d" stroke-width="2.2"/>

  <text x="278" y="86" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#1e293b">2N3904</text>
  <text x="260" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
  <text x="303" y="90" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
  <text x="303" y="145" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

  <!-- Rail +5V (Alimentation 5V) au sommet -->
  <line x1="420" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2.5"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V</text>

  <!-- Branche Bobine Relais : du +5V (haut) vers le Collecteur (bas) -->
  <line x1="420" y1="50" x2="420" y2="70" stroke="#dc2626" stroke-width="2"/>
  <rect x="405" y="70" width="30" height="48" rx="3" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <line x1="405" y1="108" x2="435" y2="80" stroke="#0369a1" stroke-width="1.8"/>
  <text x="398" y="92" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">Bobine</text>
  <text x="398" y="103" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">100 &Omega;</text>
  <line x1="420" y1="118" x2="420" y2="135" stroke="#1e293b" stroke-width="2"/>

  <!-- Connexion Collecteur C -> bas de la Bobine -->
  <line x1="295" y1="80" x2="350" y2="80" stroke="#1e293b" stroke-width="2"/>
  <line x1="350" y1="80" x2="350" y2="135" stroke="#1e293b" stroke-width="2"/>
  <line x1="350" y1="135" x2="420" y2="135" stroke="#1e293b" stroke-width="2"/>
  <circle cx="420" cy="135" r="3" fill="#1e293b"/>

  <!-- Emplacement pour Diode de Roue Libre en parallèle sur la bobine -->
  <line x1="420" y1="60" x2="510" y2="60" stroke="#dc2626" stroke-width="1.8"/>
  <circle cx="420" cy="60" r="3" fill="#dc2626"/>
  <line x1="510" y1="60" x2="510" y2="72" stroke="#dc2626" stroke-width="1.8"/>

  <rect x="475" y="72" width="70" height="44" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3,3"/>
  <text x="510" y="89" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" fill="#64748b">? Diode DRL ?</text>
  <text x="510" y="101" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">(Quel sens ?)</text>

  <line x1="510" y1="116" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="420" y1="135" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>

  <!-- Masse commune (GND) -->
  <line x1="100" y1="130" x2="100" y2="195" stroke="#1e293b" stroke-width="2"/>
  <line x1="100" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
  <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>

  <!-- Cartouches d'annotation à remplir -->
  <rect x="110" y="90" width="130" height="18" rx="4" fill="#ffffff" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="175" y="102" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#0369a1">? U_GPIO, U_RB, V_BE, I_B ?</text>

  <rect x="350" y="152" width="150" height="18" rx="4" fill="#ffffff" stroke="#dc2626" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="425" y="164" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#b91c1c">? U_alim, U_bob, V_CE, I_C ?</text>
</svg>"""

svg_ex3_corr = """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 3 annoté" style="max-width:650px; width:100%; height:auto;">
  <rect width="650" height="250" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="270" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="150" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">COMMANDE LOGIQUE (3,3 V)</text>

  <!-- Boîtier MCU -->
  <rect x="25" y="55" width="75" height="95" rx="5" fill="#0f172a"/>
  <text x="52" y="80" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">MCU</text>
  <circle cx="100" cy="75" r="3.5" fill="#fde047"/>
  <text x="92" y="69" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">3,3 V</text>
  <circle cx="100" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="92" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

  <!-- Flèche U_GPIO (vert) -->
  <line x1="110" y1="125" x2="110" y2="79" stroke="#16a34a" stroke-width="1.8"/>
  <polygon points="110,75 107,83 113,83" fill="#16a34a"/>
  <text x="102" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#16a34a">U_GPIO</text>

  <!-- Ligne vers RB avec I_B (bleu) -->
  <line x1="100" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
  <line x1="117" y1="75" x2="135" y2="75" stroke="#0284c7" stroke-width="2.5"/>
  <polygon points="138,75 130,71 130,79" fill="#0284c7"/>
  <text x="126" y="67" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">I_B</text>

  <!-- RB et U_RB (opposée à I_B) -->
  <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#1e293b">1,5 k&Omega;</text>
  <line x1="200" y1="56" x2="150" y2="56" stroke="#0284c7" stroke-width="1.6"/>
  <polygon points="146,56 153,53 153,59" fill="#0284c7"/>
  <text x="175" y="50" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">U_RB (2,6 V)</text>

  <line x1="205" y1="75" x2="265" y2="75" stroke="#1e293b" stroke-width="2"/>

  <!-- Tension V_BE (opposée à B vers E) -->
  <line x1="250" y1="125" x2="250" y2="82" stroke="#0284c7" stroke-width="1.6"/>
  <polygon points="250,78 247,86 253,86" fill="#0284c7"/>
  <text x="242" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#0369a1">V_BE (0,7V)</text>

  <!-- Maille Commande fléchée -->
  <path d="M 175 110 A 14 14 0 1 1 190 125" fill="none" stroke="#d97706" stroke-width="1.6"/>
  <polygon points="192,125 188,118 196,120" fill="#d97706"/>
  <text x="180" y="142" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b45309">Maille : U_GPIO &minus; U_RB &minus; V_BE = 0</text>

  <!-- Zone Bobine Relais -->
  <rect x="295" y="15" width="340" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
  <text x="465" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">COMMUTATION BOBINE (5 V)</text>

  <!-- Transistor NPN (2N3904) -->
  <circle cx="285" cy="115" r="24" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>
  <line x1="275" y1="100" x2="275" y2="130" stroke="#1e293b" stroke-width="3"/>
  <!-- Base B -->
  <line x1="265" y1="75" x2="265" y2="115" stroke="#1e293b" stroke-width="2"/>
  <line x1="265" y1="115" x2="275" y2="115" stroke="#1e293b" stroke-width="2"/>
  <!-- Collecteur C -->
  <line x1="275" y1="107" x2="295" y2="92" stroke="#1e293b" stroke-width="2"/>
  <line x1="295" y1="92" x2="295" y2="80" stroke="#1e293b" stroke-width="2"/>
  <!-- Emetteur E -->
  <line x1="275" y1="123" x2="295" y2="138" stroke="#1e293b" stroke-width="2"/>
  <polygon points="295,138 285,135 290,128" fill="#1e293b"/>
  <line x1="295" y1="138" x2="295" y2="195" stroke="#15803d" stroke-width="2.2"/>

  <text x="278" y="86" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#1e293b">2N3904</text>
  <text x="260" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
  <text x="303" y="90" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
  <text x="303" y="145" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

  <!-- Tension V_CE (de E vers C) -->
  <line x1="318" y1="145" x2="318" y2="88" stroke="#7c3aed" stroke-width="1.6"/>
  <polygon points="318,84 315,92 321,92" fill="#7c3aed"/>
  <text x="324" y="115" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#6d28d9">V_CE (0,2V)</text>

  <!-- Rail +5V (Alimentation 5V) et flèche U_alim -->
  <line x1="420" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2.5"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V</text>

  <line x1="580" y1="185" x2="580" y2="60" stroke="#dc2626" stroke-width="1.8"/>
  <polygon points="580,56 576,64 584,64" fill="#dc2626"/>
  <text x="588" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b91c1c">U_alim = 5 V</text>

  <!-- Branche Bobine Relais -->
  <line x1="420" y1="50" x2="420" y2="70" stroke="#dc2626" stroke-width="2"/>
  <rect x="405" y="70" width="30" height="48" rx="3" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <line x1="405" y1="108" x2="435" y2="80" stroke="#0369a1" stroke-width="1.8"/>
  <text x="398" y="92" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">Bobine</text>
  <text x="398" y="103" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">100 &Omega;</text>
  <line x1="420" y1="118" x2="420" y2="135" stroke="#1e293b" stroke-width="2"/>

  <!-- Flèche courant I_C descendant dans la bobine -->
  <line x1="390" y1="76" x2="390" y2="114" stroke="#dc2626" stroke-width="2"/>
  <polygon points="390,118 386,110 394,110" fill="#dc2626"/>
  <text x="384" y="96" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">I_C (48 mA)</text>

  <!-- Flèche U_bob (remontant, convention récepteur) -->
  <line x1="445" y1="116" x2="445" y2="78" stroke="#d97706" stroke-width="1.8"/>
  <polygon points="445,74 441,82 449,82" fill="#d97706"/>
  <text x="453" y="98" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b45309">U_bob (4,8V)</text>

  <!-- Connexion Collecteur C -> bas de la Bobine -->
  <line x1="295" y1="80" x2="350" y2="80" stroke="#1e293b" stroke-width="2"/>
  <line x1="350" y1="80" x2="350" y2="135" stroke="#1e293b" stroke-width="2"/>
  <line x1="350" y1="135" x2="420" y2="135" stroke="#1e293b" stroke-width="2"/>
  <circle cx="420" cy="135" r="3" fill="#1e293b"/>

  <!-- Diode de Roue Libre 1N4148 orientée en antiparallèle -->
  <line x1="420" y1="60" x2="510" y2="60" stroke="#dc2626" stroke-width="1.8"/>
  <circle cx="420" cy="60" r="3" fill="#dc2626"/>
  <line x1="510" y1="60" x2="510" y2="78" stroke="#dc2626" stroke-width="1.8"/>

  <!-- Cathode (barre rouge en haut au +5V) -->
  <line x1="500" y1="78" x2="520" y2="78" stroke="#dc2626" stroke-width="2.5"/>
  <!-- Triangle pointe vers le haut (Cathode) -->
  <polygon points="510,78 500,98 520,98" fill="#1e293b"/>
  <!-- Anode vers le bas (connectée au Collecteur) -->
  <line x1="510" y1="98" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="420" y1="135" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>

  <text x="526" y="85" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">1N4148 (DRL)</text>
  <text x="526" y="96" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Cathode au +5V</text>
  <text x="526" y="106" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Anode au Collecteur</text>

  <!-- Masse commune (GND) -->
  <line x1="100" y1="130" x2="100" y2="195" stroke="#1e293b" stroke-width="2"/>
  <line x1="100" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
  <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>

  <!-- Maille Puissance fléchée -->
  <path d="M 455 145 A 14 14 0 1 1 470 160" fill="none" stroke="#dc2626" stroke-width="1.6"/>
  <polygon points="472,160 468,153 476,155" fill="#dc2626"/>
  <text x="460" y="178" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b91c1c">Maille : U_alim &minus; U_bob &minus; V_CE = 0</text>
</svg>"""

from html.parser import HTMLParser
parser = HTMLParser()
parser.feed(svg_ex3_q)
parser.feed(svg_ex3_corr)
print("SVG Ex3 Q and Corr OK")
