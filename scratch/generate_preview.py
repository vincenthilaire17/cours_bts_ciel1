# -*- coding: utf-8 -*-
from html.parser import HTMLParser

def build_svg_ex2_q():
    return """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 2 non annoté" style="max-width:650px; width:100%; height:auto;">
    <rect width="650" height="250" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>

    <!-- Zone Commande -->
    <rect x="15" y="15" width="270" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
    <text x="150" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">MAILLE DE COMMANDE (3,3 V)</text>

    <!-- Boîtier Pico -->
    <rect x="15" y="55" width="85" height="95" rx="5" fill="#0f172a"/>
    <text x="45" y="105" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">Pico</text>
    <circle cx="100" cy="75" r="3.5" fill="#fde047"/>
    <text x="94" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">GP18</text>
    <circle cx="100" cy="130" r="3.5" fill="#94a3b8"/>
    <text x="94" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

    <!-- Ligne vers RB -->
    <line x1="100" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
    <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
    <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#1e293b">R_B 330 &Omega;</text>
    <line x1="205" y1="75" x2="265" y2="75" stroke="#1e293b" stroke-width="2"/>

    <!-- Zone Puissance -->
    <rect x="295" y="15" width="340" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
    <text x="465" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">MAILLE DE PUISSANCE (5 V)</text>

    <!-- Transistor NPN (TIP31) -->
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

    <text x="278" y="86" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#1e293b">TIP31</text>
    <text x="260" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
    <text x="303" y="90" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
    <text x="303" y="145" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

    <!-- Rail +5V (Alimentation 5V Varta) au sommet - Bus horizontal continu -->
    <line x1="410" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2.5"/>
    <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
    <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V (Varta)</text>

    <!-- Branche Moteur CC : descend du rail +5V (x=430) vers le Collecteur -->
    <circle cx="430" cy="50" r="3" fill="#dc2626"/>
    <line x1="430" y1="50" x2="430" y2="76" stroke="#dc2626" stroke-width="2"/>
    <circle cx="430" cy="95" r="19" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>
    <text x="430" y="100" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="12" font-weight="bold" fill="#854d0e">M</text>
    <line x1="430" y1="114" x2="430" y2="135" stroke="#1e293b" stroke-width="2"/>
    <circle cx="430" cy="135" r="3" fill="#1e293b"/>

    <!-- Branche Diode 1N4001 en antiparallèle : descend du rail +5V (x=510) vers le Collecteur -->
    <circle cx="510" cy="50" r="3" fill="#dc2626"/>
    <line x1="510" y1="50" x2="510" y2="78" stroke="#dc2626" stroke-width="1.8"/>
    <!-- Cathode en haut (au +5V) -->
    <line x1="500" y1="78" x2="520" y2="78" stroke="#dc2626" stroke-width="2.5"/>
    <!-- Triangle pointe vers le haut -->
    <polygon points="510,78 500,98 520,98" fill="#1e293b"/>
    <!-- Anode vers le bas (au Collecteur) -->
    <line x1="510" y1="98" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>
    <text x="526" y="93" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#dc2626">1N4001</text>

    <!-- Connexion Collecteur C -> bas du Moteur et Diode (bus bas sans croisement) -->
    <line x1="295" y1="80" x2="340" y2="80" stroke="#1e293b" stroke-width="2"/>
    <line x1="340" y1="80" x2="340" y2="135" stroke="#1e293b" stroke-width="2"/>
    <line x1="340" y1="135" x2="510" y2="135" stroke="#1e293b" stroke-width="2"/>

    <!-- Masse commune (GND) -->
    <line x1="100" y1="130" x2="100" y2="195" stroke="#1e293b" stroke-width="2"/>
    <line x1="100" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
    <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
    <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>
    <rect x="235" y="206" width="170" height="18" rx="4" fill="#dcfce7" stroke="#15803d"/>
    <text x="320" y="218" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#166534">MASSE COMMUNE OBLIGATOIRE</text>

    <!-- Cartouches d'annotation à remplir -->
    <rect x="110" y="90" width="130" height="18" rx="4" fill="#ffffff" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,3"/>
    <text x="175" y="102" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#0369a1">? U_GPIO, U_RB, V_BE, I_B ?</text>

    <rect x="350" y="152" width="150" height="18" rx="4" fill="#ffffff" stroke="#dc2626" stroke-width="1" stroke-dasharray="3,3"/>
    <text x="425" y="164" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#b91c1c">? U_alim, U_mot, V_CE, I_C ?</text>
  </svg>"""

def build_svg_ex2_corr():
    return """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 2 annoté" style="max-width:650px; width:100%; height:auto;">
    <rect width="650" height="250" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.2"/>

    <!-- Zone Commande -->
    <rect x="15" y="15" width="270" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
    <text x="150" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">MAILLE DE COMMANDE (3,3 V)</text>

    <!-- Pico -->
    <rect x="15" y="55" width="85" height="95" rx="5" fill="#0f172a"/>
    <text x="45" y="105" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">Pico</text>
    <circle cx="100" cy="75" r="3.5" fill="#fde047"/>
    <text x="94" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">GP18</text>
    <circle cx="100" cy="130" r="3.5" fill="#94a3b8"/>
    <text x="94" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

    <!-- Flèche U_GPIO (vert) -->
    <line x1="110" y1="125" x2="110" y2="79" stroke="#16a34a" stroke-width="1.8"/>
    <polygon points="110,75 107,83 113,83" fill="#16a34a"/>
    <text x="102" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#16a34a">U_GPIO</text>

    <!-- Ligne vers RB avec I_B (bleu) -->
    <line x1="100" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
    <line x1="117" y1="75" x2="135" y2="75" stroke="#0284c7" stroke-width="2.5"/>
    <polygon points="138,75 130,71 130,79" fill="#0284c7"/>
    <text x="126" y="67" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">I_B</text>

    <!-- R_B et U_RB (opposée à I_B) -->
    <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
    <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#1e293b">R_B 330 &Omega;</text>
    <line x1="200" y1="56" x2="150" y2="56" stroke="#0284c7" stroke-width="1.6"/>
    <polygon points="146,56 153,53 153,59" fill="#0284c7"/>
    <text x="175" y="50" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">U_RB (2,5 V)</text>

    <line x1="205" y1="75" x2="265" y2="75" stroke="#1e293b" stroke-width="2"/>

    <!-- Tension V_BE (opposée à B vers E) -->
    <line x1="250" y1="125" x2="250" y2="82" stroke="#0284c7" stroke-width="1.6"/>
    <polygon points="250,78 247,86 253,86" fill="#0284c7"/>
    <text x="242" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">V_BE (0,8V)</text>

    <!-- Maille Commande fléchée -->
    <path d="M 175 110 A 14 14 0 1 1 190 125" fill="none" stroke="#d97706" stroke-width="1.6"/>
    <polygon points="192,125 188,118 196,120" fill="#d97706"/>
    <text x="180" y="142" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b45309">Maille 1 : U_GPIO &minus; U_RB &minus; V_BE = 0</text>

    <!-- Zone Puissance -->
    <rect x="295" y="15" width="340" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
    <text x="465" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">MAILLE DE PUISSANCE (5 V)</text>

    <!-- Transistor NPN (TIP31) -->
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

    <text x="278" y="86" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#1e293b">TIP31</text>
    <text x="260" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
    <text x="303" y="90" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
    <text x="303" y="145" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

    <!-- Tension V_CE (de E vers C) -->
    <line x1="318" y1="145" x2="318" y2="88" stroke="#7c3aed" stroke-width="1.6"/>
    <polygon points="318,84 315,92 321,92" fill="#7c3aed"/>
    <text x="324" y="115" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#6d28d9">V_CE (0,2V)</text>

    <!-- Rail +5V (Alimentation 5V) et tension U_alim - Bus horizontal continu -->
    <line x1="410" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2.5"/>
    <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
    <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V (Varta)</text>

    <line x1="580" y1="185" x2="580" y2="60" stroke="#dc2626" stroke-width="1.8"/>
    <polygon points="580,56 576,64 584,64" fill="#dc2626"/>
    <text x="588" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b91c1c">U_alim = 5 V</text>

    <!-- Branche Moteur CC et U_mot (opposée à I_C) -->
    <circle cx="430" cy="50" r="3" fill="#dc2626"/>
    <line x1="430" y1="50" x2="430" y2="76" stroke="#dc2626" stroke-width="2"/>
    <circle cx="430" cy="95" r="19" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>
    <text x="430" y="100" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="12" font-weight="bold" fill="#854d0e">M</text>
    <line x1="430" y1="114" x2="430" y2="135" stroke="#1e293b" stroke-width="2"/>
    <circle cx="430" cy="135" r="3" fill="#1e293b"/>

    <!-- Flèche courant I_C descendant -->
    <line x1="395" y1="76" x2="395" y2="114" stroke="#dc2626" stroke-width="2"/>
    <polygon points="395,118 391,110 399,110" fill="#dc2626"/>
    <text x="390" y="96" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">I_C (180mA)</text>

    <!-- Flèche U_mot (remontant, convention récepteur) -->
    <line x1="465" y1="116" x2="465" y2="78" stroke="#d97706" stroke-width="1.8"/>
    <polygon points="465,74 461,82 469,82" fill="#d97706"/>
    <text x="473" y="98" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b45309">U_mot (4,8V)</text>

    <!-- Branche Diode 1N4001 en antiparallèle -->
    <circle cx="510" cy="50" r="3" fill="#dc2626"/>
    <line x1="510" y1="50" x2="510" y2="78" stroke="#dc2626" stroke-width="1.8"/>

    <!-- Cathode en haut (au +5V) -->
    <line x1="500" y1="78" x2="520" y2="78" stroke="#dc2626" stroke-width="2.5"/>
    <!-- Triangle pointe vers le haut -->
    <polygon points="510,78 500,98 520,98" fill="#1e293b"/>
    <!-- Anode vers le bas (au Collecteur) -->
    <line x1="510" y1="98" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>

    <text x="526" y="85" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">1N4001</text>
    <text x="526" y="96" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Cathode au +5V</text>
    <text x="526" y="106" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Anode au Collecteur</text>

    <!-- Connexion Collecteur C -> bas du Moteur et Diode (bus bas sans croisement) -->
    <line x1="295" y1="80" x2="340" y2="80" stroke="#1e293b" stroke-width="2"/>
    <line x1="340" y1="80" x2="340" y2="135" stroke="#1e293b" stroke-width="2"/>
    <line x1="340" y1="135" x2="510" y2="135" stroke="#1e293b" stroke-width="2"/>

    <!-- Masse commune (GND) -->
    <line x1="100" y1="130" x2="100" y2="195" stroke="#1e293b" stroke-width="2"/>
    <line x1="100" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
    <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
    <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>

    <!-- Maille Puissance fléchée -->
    <path d="M 455 145 A 14 14 0 1 1 470 160" fill="none" stroke="#dc2626" stroke-width="1.6"/>
    <polygon points="472,160 468,153 476,155" fill="#dc2626"/>
    <text x="460" y="178" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b91c1c">Maille 2 : U_alim &minus; U_mot &minus; V_CE = 0</text>
  </svg>"""

def build_svg_ex3_q():
    return """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 3 non annoté" style="max-width:650px; width:100%; height:auto;">
  <rect width="650" height="250" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="270" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="150" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">COMMANDE LOGIQUE (3,3 V)</text>

  <!-- Boîtier MCU (Pico / Arduino) -->
  <rect x="15" y="55" width="85" height="95" rx="5" fill="#0f172a"/>
  <text x="45" y="105" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">MCU</text>
  <circle cx="100" cy="75" r="3.5" fill="#fde047"/>
  <text x="94" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">3,3 V</text>
  <circle cx="100" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="94" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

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

  <!-- Rail +5V (Alimentation 5V) au sommet - Bus horizontal continu -->
  <line x1="410" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2.5"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V</text>

  <!-- Branche Bobine Relais : descend du rail +5V (x=430) vers le Collecteur -->
  <circle cx="430" cy="50" r="3" fill="#dc2626"/>
  <line x1="430" y1="50" x2="430" y2="70" stroke="#dc2626" stroke-width="2"/>
  <rect x="415" y="70" width="30" height="48" rx="3" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <line x1="415" y1="108" x2="445" y2="80" stroke="#0369a1" stroke-width="1.8"/>
  <text x="408" y="92" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">Bobine</text>
  <text x="408" y="103" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">100 &Omega;</text>
  <line x1="430" y1="118" x2="430" y2="135" stroke="#1e293b" stroke-width="2"/>
  <circle cx="430" cy="135" r="3" fill="#1e293b"/>

  <!-- Emplacement pour Diode de Roue Libre en parallèle sur la bobine -->
  <circle cx="510" cy="50" r="3" fill="#dc2626"/>
  <line x1="510" y1="50" x2="510" y2="72" stroke="#dc2626" stroke-width="1.8"/>

  <rect x="475" y="72" width="70" height="44" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3,3"/>
  <text x="510" y="89" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" fill="#64748b">? Diode DRL ?</text>
  <text x="510" y="101" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">(Quel sens ?)</text>

  <line x1="510" y1="116" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>

  <!-- Connexion Collecteur C -> bas de la Bobine et DRL (bus bas sans croisement) -->
  <line x1="295" y1="80" x2="340" y2="80" stroke="#1e293b" stroke-width="2"/>
  <line x1="340" y1="80" x2="340" y2="135" stroke="#1e293b" stroke-width="2"/>
  <line x1="340" y1="135" x2="510" y2="135" stroke="#1e293b" stroke-width="2"/>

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

def build_svg_ex3_corr():
    return """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 3 annoté" style="max-width:650px; width:100%; height:auto;">
  <rect width="650" height="250" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="270" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="150" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">COMMANDE LOGIQUE (3,3 V)</text>

  <!-- Boîtier MCU -->
  <rect x="15" y="55" width="85" height="95" rx="5" fill="#0f172a"/>
  <text x="45" y="105" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">MCU</text>
  <circle cx="100" cy="75" r="3.5" fill="#fde047"/>
  <text x="94" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">3,3 V</text>
  <circle cx="100" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="94" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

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
  <text x="242" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">V_BE (0,7V)</text>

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
  <text x="324" y="115" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#6d28d9">V_CE (0,2V)</text>

  <!-- Rail +5V (Alimentation 5V) et flèche U_alim - Bus horizontal continu -->
  <line x1="410" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2.5"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V</text>

  <line x1="580" y1="185" x2="580" y2="60" stroke="#dc2626" stroke-width="1.8"/>
  <polygon points="580,56 576,64 584,64" fill="#dc2626"/>
  <text x="588" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b91c1c">U_alim = 5 V</text>

  <!-- Branche Bobine Relais -->
  <circle cx="430" cy="50" r="3" fill="#dc2626"/>
  <line x1="430" y1="50" x2="430" y2="70" stroke="#dc2626" stroke-width="2"/>
  <rect x="415" y="70" width="30" height="48" rx="3" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <line x1="415" y1="108" x2="445" y2="80" stroke="#0369a1" stroke-width="1.8"/>
  <text x="408" y="92" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">Bobine</text>
  <text x="408" y="103" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">100 &Omega;</text>
  <line x1="430" y1="118" x2="430" y2="135" stroke="#1e293b" stroke-width="2"/>
  <circle cx="430" cy="135" r="3" fill="#1e293b"/>

  <!-- Flèche courant I_C descendant dans la bobine -->
  <line x1="395" y1="76" x2="395" y2="114" stroke="#dc2626" stroke-width="2"/>
  <polygon points="395,118 391,110 399,110" fill="#dc2626"/>
  <text x="390" y="96" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">I_C (48 mA)</text>

  <!-- Flèche U_bob (remontant, convention récepteur) -->
  <line x1="465" y1="116" x2="465" y2="78" stroke="#d97706" stroke-width="1.8"/>
  <polygon points="465,74 461,82 469,82" fill="#d97706"/>
  <text x="473" y="98" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b45309">U_bob (4,8V)</text>

  <!-- Branche Diode de Roue Libre 1N4148 orientée en antiparallèle -->
  <circle cx="510" cy="50" r="3" fill="#dc2626"/>
  <line x1="510" y1="50" x2="510" y2="78" stroke="#dc2626" stroke-width="1.8"/>

  <!-- Cathode (barre rouge en haut au +5V) -->
  <line x1="500" y1="78" x2="520" y2="78" stroke="#dc2626" stroke-width="2.5"/>
  <!-- Triangle pointe vers le haut (Cathode) -->
  <polygon points="510,78 500,98 520,98" fill="#1e293b"/>
  <!-- Anode vers le bas (connectée au Collecteur) -->
  <line x1="510" y1="98" x2="510" y2="135" stroke="#1e293b" stroke-width="1.8"/>

  <text x="526" y="85" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">1N4148 (DRL)</text>
  <text x="526" y="96" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Cathode au +5V</text>
  <text x="526" y="106" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Anode au Collecteur</text>

  <!-- Connexion Collecteur C -> bas de la Bobine et DRL (bus bas sans croisement) -->
  <line x1="295" y1="80" x2="340" y2="80" stroke="#1e293b" stroke-width="2"/>
  <line x1="340" y1="80" x2="340" y2="135" stroke="#1e293b" stroke-width="2"/>
  <line x1="340" y1="135" x2="510" y2="135" stroke="#1e293b" stroke-width="2"/>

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

if __name__ == "__main__":
    ex2_q = build_svg_ex2_q()
    ex2_corr = build_svg_ex2_corr()
    ex3_q = build_svg_ex3_q()
    ex3_corr = build_svg_ex3_corr()

    html_content = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Preview Schémas Ex2 et Ex3</title>
<style>
  body {{ font-family: sans-serif; background: #e2e8f0; padding: 20px; }}
  .card {{ background: white; border-radius: 8px; padding: 16px; margin-bottom: 24px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
  h2 {{ margin-top: 0; color: #1e293b; font-size: 16px; }}
</style>
</head>
<body>

<div class="card">
  <h2>Exercice 2 — Énoncé (Moteur CC + TIP31)</h2>
  {ex2_q}
</div>

<div class="card">
  <h2>Exercice 2 — Corrigé (Moteur CC + TIP31)</h2>
  {ex2_corr}
</div>

<div class="card">
  <h2>Exercice 3 — Énoncé (Relais + 2N3904)</h2>
  {ex3_q}
</div>

<div class="card">
  <h2>Exercice 3 — Corrigé (Relais + 2N3904)</h2>
  {ex3_corr}
</div>

</body>
</html>
"""

    parser = HTMLParser()
    parser.feed(html_content)
    print("Preview HTML parsed perfectly!")

    with open("scratch/preview_schematics.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Successfully generated scratch/preview_schematics.html")
