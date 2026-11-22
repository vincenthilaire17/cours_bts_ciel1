import xml.etree.ElementTree as ET

# Test all 6 SVGs (3 exercise question schematics + 3 correction schematics)

svg_ex1_q = """<svg viewBox="0 0 520 180" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 1 non annoté">
  <rect width="520" height="180" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
  <!-- Boîtier Pico -->
  <rect x="25" y="35" width="85" height="105" rx="6" fill="#0f172a"/>
  <text x="67" y="65" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">Pico</text>
  <text x="67" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#94a3b8">RP2040</text>
  <circle cx="110" cy="55" r="3.5" fill="#fde047"/>
  <text x="100" y="58" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">GP16</text>
  <circle cx="110" cy="120" r="3.5" fill="#94a3b8"/>
  <text x="100" y="123" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

  <!-- Ligne supérieure vers R -->
  <line x1="110" y1="55" x2="210" y2="55" stroke="#1e293b" stroke-width="2"/>
  <rect x="210" y="45" width="75" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="247" y="59" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#1e293b">R</text>
  
  <!-- Ligne vers LED -->
  <line x1="285" y1="55" x2="380" y2="55" stroke="#1e293b" stroke-width="2"/>
  <line x1="380" y1="55" x2="380" y2="70" stroke="#1e293b" stroke-width="2"/>
  <g transform="translate(380, 70)">
    <line x1="-14" y1="20" x2="14" y2="20" stroke="#dc2626" stroke-width="2.2"/>
    <polygon points="0,20 -12,0 12,0" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
    <line x1="0" y1="20" x2="0" y2="50" stroke="#1e293b" stroke-width="2"/>
    <line x1="14" y1="4" x2="25" y2="-7" stroke="#eab308" stroke-width="1.6"/>
    <polygon points="25,-7 20,-3 23,0" fill="#eab308"/>
    <line x1="18" y1="12" x2="29" y2="1" stroke="#eab308" stroke-width="1.6"/>
    <polygon points="29,1 24,5 27,8" fill="#eab308"/>
    <text x="-16" y="14" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#dc2626">LED rouge</text>
  </g>

  <!-- Ligne retour GND -->
  <line x1="380" y1="120" x2="110" y2="120" stroke="#1e293b" stroke-width="2"/>
  <line x1="110" y1="120" x2="110" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="102" y1="135" x2="118" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="105" y1="139" x2="115" y2="139" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="108" y1="143" x2="112" y2="143" stroke="#1e293b" stroke-width="1.2"/>

  <!-- Cartouches d'annotation à remplir -->
  <rect x="145" y="20" width="145" height="18" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="217" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#64748b">? Flécher U_R et I_F ?</text>
  
  <rect x="405" y="75" width="100" height="18" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="455" y="87" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#64748b">? Flécher U_F ?</text>

  <rect x="15" y="150" width="135" height="18" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="82" y="162" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#64748b">? Flécher U_GPIO ?</text>

  <circle cx="247" cy="92" r="15" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3,3"/>
  <text x="247" y="95" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">Maille ?</text>
</svg>"""

svg_ex1_corr = """<svg viewBox="0 0 520 180" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 1 annoté">
  <rect width="520" height="180" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.2"/>
  <!-- Boîtier Pico -->
  <rect x="25" y="35" width="85" height="105" rx="6" fill="#0f172a"/>
  <text x="67" y="65" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#38bdf8">Pico</text>
  <text x="67" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#94a3b8">RP2040</text>
  <circle cx="110" cy="55" r="3.5" fill="#fde047"/>
  <text x="100" y="58" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#fde047">GP16</text>
  <circle cx="110" cy="120" r="3.5" fill="#94a3b8"/>
  <text x="100" y="123" text-anchor="end" font-family="Consolas, monospace" font-size="8.5" fill="#94a3b8">GND</text>

  <!-- Tension U_GPIO -->
  <line x1="125" y1="116" x2="125" y2="59" stroke="#16a34a" stroke-width="2"/>
  <polygon points="125,55 121,63 129,63" fill="#16a34a"/>
  <text x="133" y="90" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#15803d">U_GPIO = 3,3 V</text>

  <!-- Courant I_F (rouge) -->
  <line x1="110" y1="55" x2="210" y2="55" stroke="#1e293b" stroke-width="2"/>
  <line x1="150" y1="55" x2="175" y2="55" stroke="#dc2626" stroke-width="2.5"/>
  <polygon points="180,55 172,51 172,59" fill="#dc2626"/>
  <text x="165" y="47" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#dc2626">I_F</text>

  <!-- Résistance R et tension U_R (convention récepteur : flèche opposée au courant) -->
  <rect x="210" y="45" width="75" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="247" y="59" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#1e293b">R</text>
  
  <line x1="280" y1="35" x2="215" y2="35" stroke="#0284c7" stroke-width="1.8"/>
  <polygon points="210,35 218,31 218,39" fill="#0284c7"/>
  <text x="247" y="27" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#0369a1">U_R = R · I_F (1,3 V)</text>

  <!-- Ligne vers LED -->
  <line x1="285" y1="55" x2="380" y2="55" stroke="#1e293b" stroke-width="2"/>
  <line x1="380" y1="55" x2="380" y2="70" stroke="#1e293b" stroke-width="2"/>
  <g transform="translate(380, 70)">
    <line x1="-14" y1="20" x2="14" y2="20" stroke="#dc2626" stroke-width="2.2"/>
    <polygon points="0,20 -12,0 12,0" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
    <line x1="0" y1="20" x2="0" y2="50" stroke="#1e293b" stroke-width="2"/>
    <line x1="14" y1="4" x2="25" y2="-7" stroke="#eab308" stroke-width="1.6"/>
    <polygon points="25,-7 20,-3 23,0" fill="#eab308"/>
    <line x1="18" y1="12" x2="29" y2="1" stroke="#eab308" stroke-width="1.6"/>
    <polygon points="29,1 24,5 27,8" fill="#eab308"/>
    <text x="-16" y="14" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#dc2626">LED rouge</text>
  </g>

  <!-- Tension U_F (vers le haut, opposée au courant descendant) -->
  <line x1="405" y1="115" x2="405" y2="75" stroke="#7c3aed" stroke-width="1.8"/>
  <polygon points="405,70 401,78 409,78" fill="#7c3aed"/>
  <text x="414" y="96" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#6d28d9">U_F = 2,0 V</text>

  <!-- Ligne retour GND -->
  <line x1="380" y1="120" x2="110" y2="120" stroke="#1e293b" stroke-width="2"/>
  <line x1="110" y1="120" x2="110" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="102" y1="135" x2="118" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="105" y1="139" x2="115" y2="139" stroke="#1e293b" stroke-width="1.5"/>
  <line x1="108" y1="143" x2="112" y2="143" stroke="#1e293b" stroke-width="1.2"/>

  <!-- Flèche boucle de maille horaire -->
  <path d="M 235 80 A 18 18 0 1 1 260 98" fill="none" stroke="#d97706" stroke-width="2"/>
  <polygon points="263,98 259,90 267,93" fill="#d97706"/>
  <text x="247" y="125" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b45309">+ U_GPIO - U_R - U_F = 0</text>
</svg>"""

ET.fromstring(svg_ex1_q)
ET.fromstring(svg_ex1_corr)
print('Ex1 SVGs OK')

# Exercise 2 SVGs
svg_ex2_q = """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 2 non annoté">
  <rect width="650" height="250" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="280" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="155" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">MAILLE DE COMMANDE (3,3 V)</text>

  <!-- Pico -->
  <rect x="25" y="55" width="70" height="95" rx="5" fill="#0f172a"/>
  <text x="60" y="85" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#38bdf8">Pico</text>
  <circle cx="95" cy="75" r="3.5" fill="#fde047"/>
  <text x="88" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#fde047">GP18</text>
  <circle cx="95" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="88" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#94a3b8">GND</text>

  <!-- Ligne vers RB -->
  <line x1="95" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
  <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">R_B 330Ω</text>
  <line x1="205" y1="75" x2="280" y2="75" stroke="#1e293b" stroke-width="2"/>

  <!-- Zone Puissance -->
  <rect x="310" y="15" width="325" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
  <text x="472" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">MAILLE DE PUISSANCE (5 V)</text>

  <!-- Transistor NPN (TIP31) -->
  <circle cx="300" cy="95" r="24" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="80" x2="290" y2="110" stroke="#1e293b" stroke-width="3"/>
  <line x1="280" y1="75" x2="290" y2="85" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="88" x2="310" y2="72" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="102" x2="310" y2="118" stroke="#1e293b" stroke-width="2"/>
  <polygon points="310,118 300,115 305,108" fill="#1e293b"/>
  <text x="298" y="64" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#1e293b">TIP31</text>
  <text x="278" y="94" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
  <text x="318" y="72" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
  <text x="318" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

  <!-- Collecteur vers Moteur et Diode -->
  <line x1="310" y1="72" x2="430" y2="72" stroke="#dc2626" stroke-width="2"/>
  
  <!-- Moteur CC -->
  <circle cx="430" cy="100" r="18" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>
  <text x="430" y="104" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#854d0e">M</text>
  <line x1="430" y1="72" x2="430" y2="82" stroke="#dc2626" stroke-width="2"/>
  <line x1="430" y1="118" x2="430" y2="135" stroke="#dc2626" stroke-width="2"/>

  <!-- Diode 1N4001 en antiparallèle -->
  <line x1="430" y1="72" x2="500" y2="72" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="500" y1="72" x2="500" y2="88" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="490" y1="88" x2="510" y2="88" stroke="#dc2626" stroke-width="2.5"/>
  <polygon points="500,88 490,108 510,108" fill="#1e293b"/>
  <line x1="500" y1="108" x2="500" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="430" y1="135" x2="500" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <text x="515" y="102" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#dc2626">1N4001</text>

  <!-- Rail +5V (Alimentation 5V) -->
  <line x1="430" y1="50" x2="430" y2="72" stroke="#dc2626" stroke-width="2"/>
  <line x1="430" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V (Varta)</text>

  <!-- Masse commune (GND) -->
  <line x1="95" y1="130" x2="95" y2="195" stroke="#1e293b" stroke-width="2"/>
  <line x1="95" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <line x1="310" y1="118" x2="310" y2="195" stroke="#15803d" stroke-width="2"/>
  <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
  <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>
  <rect x="235" y="205" width="170" height="18" rx="4" fill="#dcfce7" stroke="#15803d"/>
  <text x="320" y="217" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#166534">MASSE COMMUNE OBLIGATOIRE</text>

  <!-- Cartouches d'annotation à remplir -->
  <rect x="115" y="90" width="125" height="18" rx="4" fill="#ffffff" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="177" y="102" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#0369a1">? U_GPIO, U_RB, V_BE, I_B ?</text>

  <rect x="360" y="150" width="145" height="18" rx="4" fill="#ffffff" stroke="#dc2626" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="432" y="162" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#b91c1c">? U_alim, U_mot, V_CE, I_C ?</text>
</svg>"""

svg_ex2_corr = """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 2 annoté">
  <rect width="650" height="250" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="280" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="155" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">MAILLE DE COMMANDE (3,3 V)</text>

  <!-- Pico -->
  <rect x="25" y="55" width="70" height="95" rx="5" fill="#0f172a"/>
  <text x="60" y="85" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#38bdf8">Pico</text>
  <circle cx="95" cy="75" r="3.5" fill="#fde047"/>
  <text x="88" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#fde047">GP18</text>
  <circle cx="95" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="88" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#94a3b8">GND</text>

  <!-- Flèche U_GPIO (vert) -->
  <line x1="105" y1="125" x2="105" y2="79" stroke="#16a34a" stroke-width="1.8"/>
  <polygon points="105,75 102,83 108,83" fill="#16a34a"/>
  <text x="96" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#16a34a">U_GPIO</text>

  <!-- Ligne vers RB avec I_B (bleu) -->
  <line x1="95" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
  <line x1="112" y1="75" x2="132" y2="75" stroke="#0284c7" stroke-width="2.5"/>
  <polygon points="135,75 127,71 127,79" fill="#0284c7"/>
  <text x="123" y="67" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">I_B</text>

  <!-- R_B et U_RB (opposée à I_B) -->
  <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">R_B 330Ω</text>
  <line x1="200" y1="56" x2="150" y2="56" stroke="#0284c7" stroke-width="1.6"/>
  <polygon points="146,56 153,53 153,59" fill="#0284c7"/>
  <text x="175" y="50" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">U_RB (2,5 V)</text>

  <line x1="205" y1="75" x2="280" y2="75" stroke="#1e293b" stroke-width="2"/>

  <!-- Tension V_BE (opposée à B vers E) -->
  <line x1="265" y1="125" x2="265" y2="82" stroke="#0284c7" stroke-width="1.6"/>
  <polygon points="265,78 262,86 268,86" fill="#0284c7"/>
  <text x="257" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#0369a1">V_BE (0,8V)</text>

  <!-- Maille Commande fléchée -->
  <path d="M 175 110 A 14 14 0 1 1 190 125" fill="none" stroke="#d97706" stroke-width="1.6"/>
  <polygon points="192,125 188,118 196,120" fill="#d97706"/>
  <text x="180" y="142" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b45309">Maille 1 : U_GPIO - U_RB - V_BE = 0</text>

  <!-- Zone Puissance -->
  <rect x="310" y="15" width="325" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
  <text x="472" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">MAILLE DE PUISSANCE (5 V)</text>

  <!-- Transistor NPN (TIP31) -->
  <circle cx="300" cy="95" r="24" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="80" x2="290" y2="110" stroke="#1e293b" stroke-width="3"/>
  <line x1="280" y1="75" x2="290" y2="85" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="88" x2="310" y2="72" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="102" x2="310" y2="118" stroke="#1e293b" stroke-width="2"/>
  <polygon points="310,118 300,115 305,108" fill="#1e293b"/>
  <text x="298" y="64" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#1e293b">TIP31</text>
  <text x="278" y="94" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
  <text x="318" y="72" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
  <text x="318" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

  <!-- Tension V_CE (de E vers C) -->
  <line x1="335" y1="125" x2="335" y2="78" stroke="#7c3aed" stroke-width="1.6"/>
  <polygon points="335,74 332,82 338,82" fill="#7c3aed"/>
  <text x="342" y="105" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#6d28d9">V_CE (0,2V)</text>

  <!-- Collecteur vers Moteur et Diode avec I_C -->
  <line x1="310" y1="72" x2="430" y2="72" stroke="#dc2626" stroke-width="2"/>
  
  <!-- Moteur CC et U_mot (opposée à I_C) -->
  <circle cx="430" cy="100" r="18" fill="#fef9c3" stroke="#ca8a04" stroke-width="2"/>
  <text x="430" y="104" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11" font-weight="bold" fill="#854d0e">M</text>
  <line x1="430" y1="72" x2="430" y2="82" stroke="#dc2626" stroke-width="2"/>
  <line x1="430" y1="118" x2="430" y2="135" stroke="#dc2626" stroke-width="2"/>
  
  <!-- Flèche courant I_C descendant -->
  <line x1="400" y1="78" x2="400" y2="115" stroke="#dc2626" stroke-width="2"/>
  <polygon points="400,120 396,112 404,112" fill="#dc2626"/>
  <text x="392" y="98" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">I_C (180mA)</text>

  <!-- Flèche U_mot (remontant, convention récepteur) -->
  <line x1="455" y1="120" x2="455" y2="82" stroke="#d97706" stroke-width="1.8"/>
  <polygon points="455,78 451,86 459,86" fill="#d97706"/>
  <text x="463" y="103" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b45309">U_mot (4,8V)</text>

  <!-- Diode 1N4001 en antiparallèle -->
  <line x1="430" y1="72" x2="520" y2="72" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="520" y1="72" x2="520" y2="88" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="510" y1="88" x2="530" y2="88" stroke="#dc2626" stroke-width="2.5"/>
  <polygon points="520,88 510,108 530,108" fill="#1e293b"/>
  <line x1="520" y1="108" x2="520" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="430" y1="135" x2="520" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <text x="535" y="102" font-family="Segoe UI, sans-serif" font-size="8.5" fill="#dc2626">1N4001</text>
  <text x="535" y="112" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">(Cathode au +5V)</text>

  <!-- Rail +5V (Alimentation 5V) et tension U_alim -->
  <line x1="430" y1="50" x2="430" y2="72" stroke="#dc2626" stroke-width="2"/>
  <line x1="430" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V (Varta)</text>

  <line x1="580" y1="185" x2="580" y2="60" stroke="#dc2626" stroke-width="1.8"/>
  <polygon points="580,56 576,64 584,64" fill="#dc2626"/>
  <text x="588" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b91c1c">U_alim = 5 V</text>

  <!-- Masse commune (GND) -->
  <line x1="95" y1="130" x2="95" y2="195" stroke="#1e293b" stroke-width="2"/>
  <line x1="95" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <line x1="310" y1="118" x2="310" y2="195" stroke="#15803d" stroke-width="2"/>
  <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
  <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>

  <!-- Maille Puissance fléchée -->
  <path d="M 465 145 A 14 14 0 1 1 480 160" fill="none" stroke="#dc2626" stroke-width="1.6"/>
  <polygon points="482,160 478,153 486,155" fill="#dc2626"/>
  <text x="470" y="178" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b91c1c">Maille 2 : U_alim - U_mot - V_CE = 0</text>
</svg>"""

ET.fromstring(svg_ex2_q)
ET.fromstring(svg_ex2_corr)
print('Ex2 SVGs OK')

# Exercise 3 SVGs
svg_ex3_q = """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 3 non annoté">
  <rect width="650" height="250" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="280" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="155" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">COMMANDE LOGIQUE (3,3 V)</text>

  <!-- Sortie Logique MCU -->
  <rect x="25" y="55" width="70" height="95" rx="5" fill="#0f172a"/>
  <text x="60" y="85" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10" font-weight="bold" fill="#38bdf8">MCU</text>
  <circle cx="95" cy="75" r="3.5" fill="#fde047"/>
  <text x="88" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#fde047">3,3 V</text>
  <circle cx="95" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="88" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#94a3b8">GND</text>

  <!-- Ligne vers RB -->
  <line x1="95" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
  <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">R_B à calc.</text>
  <line x1="205" y1="75" x2="280" y2="75" stroke="#1e293b" stroke-width="2"/>

  <!-- Zone Bobine Relais -->
  <rect x="310" y="15" width="325" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
  <text x="472" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">COMMUTATION BOBINE (5 V)</text>

  <!-- Transistor NPN (2N3904) -->
  <circle cx="300" cy="95" r="24" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="80" x2="290" y2="110" stroke="#1e293b" stroke-width="3"/>
  <line x1="280" y1="75" x2="290" y2="85" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="88" x2="310" y2="72" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="102" x2="310" y2="118" stroke="#1e293b" stroke-width="2"/>
  <polygon points="310,118 300,115 305,108" fill="#1e293b"/>
  <text x="296" y="64" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#1e293b">2N3904</text>
  <text x="278" y="94" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
  <text x="318" y="72" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
  <text x="318" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

  <!-- Collecteur vers Bobine Relais -->
  <line x1="310" y1="72" x2="430" y2="72" stroke="#dc2626" stroke-width="2"/>
  
  <!-- Bobine Relais (symbole normalisé rectangle barré) -->
  <line x1="430" y1="50" x2="430" y2="80" stroke="#dc2626" stroke-width="2"/>
  <rect x="415" y="80" width="30" height="45" rx="3" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <line x1="415" y1="115" x2="445" y2="90" stroke="#0369a1" stroke-width="1.8"/>
  <line x1="430" y1="125" x2="430" y2="135" stroke="#dc2626" stroke-width="2"/>
  <text x="408" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">Bobine</text>
  <text x="408" y="116" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">100 Ω</text>

  <!-- Emplacement pour Diode de Roue Libre à placer par l'élève -->
  <line x1="430" y1="72" x2="520" y2="72" stroke="#1e293b" stroke-width="1.6"/>
  <line x1="430" y1="135" x2="520" y2="135" stroke="#1e293b" stroke-width="1.6"/>
  <rect x="485" y="80" width="70" height="45" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3,3"/>
  <text x="520" y="98" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8" fill="#64748b">? Diode DRL ?</text>
  <text x="520" y="110" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#64748b">(Quel sens ?)</text>

  <!-- Rail +5V (Alimentation 5V) -->
  <line x1="430" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V</text>

  <!-- Masse commune (GND) -->
  <line x1="95" y1="130" x2="95" y2="195" stroke="#1e293b" stroke-width="2"/>
  <line x1="95" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <line x1="310" y1="118" x2="310" y2="195" stroke="#15803d" stroke-width="2"/>
  <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
  <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>

  <!-- Cartouches d'annotation à remplir -->
  <rect x="115" y="90" width="125" height="18" rx="4" fill="#ffffff" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="177" y="102" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#0369a1">? U_GPIO, U_RB, V_BE, I_B ?</text>

  <rect x="360" y="150" width="145" height="18" rx="4" fill="#ffffff" stroke="#dc2626" stroke-width="1" stroke-dasharray="3,3"/>
  <text x="432" y="162" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#b91c1c">? U_alim, U_bob, V_CE, I_C ?</text>
</svg>"""

svg_ex3_corr = """<svg viewBox="0 0 650 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma Exercice 3 annoté">
  <rect width="650" height="250" rx="6" fill="#f0fdf4" stroke="#86efac" stroke-width="1.2"/>

  <!-- Zone Commande -->
  <rect x="15" y="15" width="280" height="220" rx="6" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.2"/>
  <text x="155" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#0369a1">COMMANDE LOGIQUE (3,3 V)</text>

  <!-- MCU -->
  <rect x="25" y="55" width="70" height="95" rx="5" fill="#0f172a"/>
  <text x="60" y="85" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10" font-weight="bold" fill="#38bdf8">MCU</text>
  <circle cx="95" cy="75" r="3.5" fill="#fde047"/>
  <text x="88" y="78" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#fde047">3,3 V</text>
  <circle cx="95" cy="130" r="3.5" fill="#94a3b8"/>
  <text x="88" y="133" text-anchor="end" font-family="Consolas, monospace" font-size="8" fill="#94a3b8">GND</text>

  <!-- Flèche U_GPIO (vert) -->
  <line x1="105" y1="125" x2="105" y2="79" stroke="#16a34a" stroke-width="1.8"/>
  <polygon points="105,75 102,83 108,83" fill="#16a34a"/>
  <text x="96" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#16a34a">U_GPIO</text>

  <!-- Ligne vers RB avec I_B (bleu) -->
  <line x1="95" y1="75" x2="145" y2="75" stroke="#1e293b" stroke-width="2"/>
  <line x1="112" y1="75" x2="132" y2="75" stroke="#0284c7" stroke-width="2.5"/>
  <polygon points="135,75 127,71 127,79" fill="#0284c7"/>
  <text x="123" y="67" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">I_B</text>

  <!-- R_B et U_RB (opposée à I_B) -->
  <rect x="145" y="65" width="60" height="20" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="175" y="79" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="bold" fill="#1e293b">1,5 kΩ</text>
  <line x1="200" y1="56" x2="150" y2="56" stroke="#0284c7" stroke-width="1.6"/>
  <polygon points="146,56 153,53 153,59" fill="#0284c7"/>
  <text x="175" y="50" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0369a1">U_RB (2,6 V)</text>

  <line x1="205" y1="75" x2="280" y2="75" stroke="#1e293b" stroke-width="2"/>

  <!-- Tension V_BE (opposée à B vers E) -->
  <line x1="265" y1="125" x2="265" y2="82" stroke="#0284c7" stroke-width="1.6"/>
  <polygon points="265,78 262,86 268,86" fill="#0284c7"/>
  <text x="257" y="105" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#0369a1">V_BE (0,7V)</text>

  <!-- Maille Commande fléchée -->
  <path d="M 175 110 A 14 14 0 1 1 190 125" fill="none" stroke="#d97706" stroke-width="1.6"/>
  <polygon points="192,125 188,118 196,120" fill="#d97706"/>
  <text x="180" y="142" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b45309">Maille : U_GPIO - U_RB - V_BE = 0</text>

  <!-- Zone Bobine -->
  <rect x="310" y="15" width="325" height="220" rx="6" fill="#fef2f2" stroke="#fecaca" stroke-width="1.2"/>
  <text x="472" y="32" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="bold" fill="#b91c1c">COMMUTATION BOBINE (5 V)</text>

  <!-- Transistor NPN (2N3904) -->
  <circle cx="300" cy="95" r="24" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="80" x2="290" y2="110" stroke="#1e293b" stroke-width="3"/>
  <line x1="280" y1="75" x2="290" y2="85" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="88" x2="310" y2="72" stroke="#1e293b" stroke-width="2"/>
  <line x1="290" y1="102" x2="310" y2="118" stroke="#1e293b" stroke-width="2"/>
  <polygon points="310,118 300,115 305,108" fill="#1e293b"/>
  <text x="296" y="64" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#1e293b">2N3904</text>
  <text x="278" y="94" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#0284c7">B</text>
  <text x="318" y="72" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">C</text>
  <text x="318" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#15803d">E</text>

  <!-- Tension V_CE (de E vers C) -->
  <line x1="335" y1="125" x2="335" y2="78" stroke="#7c3aed" stroke-width="1.6"/>
  <polygon points="335,74 332,82 338,82" fill="#7c3aed"/>
  <text x="342" y="105" font-family="Segoe UI, sans-serif" font-size="8" font-weight="bold" fill="#6d28d9">V_CE (0,2V)</text>

  <!-- Collecteur vers Bobine Relais -->
  <line x1="310" y1="72" x2="430" y2="72" stroke="#dc2626" stroke-width="2"/>
  
  <!-- Bobine Relais -->
  <line x1="430" y1="50" x2="430" y2="80" stroke="#dc2626" stroke-width="2"/>
  <rect x="415" y="80" width="30" height="45" rx="3" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <line x1="415" y1="115" x2="445" y2="90" stroke="#0369a1" stroke-width="1.8"/>
  <line x1="430" y1="125" x2="430" y2="135" stroke="#dc2626" stroke-width="2"/>

  <!-- Flèche courant I_C descendant -->
  <line x1="400" y1="78" x2="400" y2="115" stroke="#dc2626" stroke-width="2"/>
  <polygon points="400,120 396,112 404,112" fill="#dc2626"/>
  <text x="392" y="98" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">I_C (48 mA)</text>

  <!-- Flèche U_bob (remontant, convention récepteur) -->
  <line x1="455" y1="120" x2="455" y2="82" stroke="#d97706" stroke-width="1.8"/>
  <polygon points="455,78 451,86 459,86" fill="#d97706"/>
  <text x="463" y="103" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b45309">U_bob (4,8V)</text>

  <!-- Diode 1N4001 orientée en antiparallèle -->
  <line x1="430" y1="72" x2="520" y2="72" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="520" y1="72" x2="520" y2="88" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="510" y1="88" x2="530" y2="88" stroke="#dc2626" stroke-width="2.5"/>
  <polygon points="520,88 510,108 530,108" fill="#1e293b"/>
  <line x1="520" y1="108" x2="520" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <line x1="430" y1="135" x2="520" y2="135" stroke="#1e293b" stroke-width="1.8"/>
  <text x="535" y="98" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#dc2626">Diode DRL</text>
  <text x="535" y="108" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Cathode au +5V</text>
  <text x="535" y="118" font-family="Segoe UI, sans-serif" font-size="7.5" fill="#166534">Anode au Collecteur</text>

  <!-- Rail +5V (Alimentation 5V) et tension U_alim -->
  <line x1="430" y1="50" x2="580" y2="50" stroke="#dc2626" stroke-width="2"/>
  <circle cx="580" cy="50" r="3.5" fill="#dc2626"/>
  <text x="590" y="54" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#dc2626">+5 V</text>

  <line x1="580" y1="185" x2="580" y2="60" stroke="#dc2626" stroke-width="1.8"/>
  <polygon points="580,56 576,64 584,64" fill="#dc2626"/>
  <text x="588" y="125" font-family="Segoe UI, sans-serif" font-size="8.5" font-weight="bold" fill="#b91c1c">U_alim = 5 V</text>

  <!-- Masse commune (GND) -->
  <line x1="95" y1="130" x2="95" y2="195" stroke="#1e293b" stroke-width="2"/>
  <line x1="95" y1="195" x2="580" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <line x1="310" y1="118" x2="310" y2="195" stroke="#15803d" stroke-width="2"/>
  <circle cx="580" cy="195" r="3.5" fill="#1e293b"/>
  <text x="590" y="199" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">GND (Masse)</text>

  <!-- Maille Puissance fléchée -->
  <path d="M 465 145 A 14 14 0 1 1 480 160" fill="none" stroke="#dc2626" stroke-width="1.6"/>
  <polygon points="482,160 478,153 486,155" fill="#dc2626"/>
  <text x="470" y="178" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="7.5" font-weight="bold" fill="#b91c1c">Maille : U_alim - U_bob - V_CE = 0</text>
</svg>"""

ET.fromstring(svg_ex3_q)
ET.fromstring(svg_ex3_corr)
print('Ex3 SVGs OK')
print('ALL 6 SVGS VALIDATED!')
