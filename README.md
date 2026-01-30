🚀 MoonMath (Python Pip Package)

The Intelligent Lunar Navigation & Life Support Engine

MoonMath is a metamorphic physics suite designed to calculate every constant of a lunar journey—from the GPS-coordinated "Point of Attack" on Earth to the life-support requirements of the return transit.
🌍 Multi-Language Overview | Aperçu | 概览 | Panoramica
Language	Purpose	Mission Statement
English	Global Standard	To provide precise mathematical constants for lunar transit.
Français	Precision Engineering	Fournir des constantes mathématiques précises pour le transit lunaire.
中文 (Chinese)	Scale & Efficiency	为月球运载提供精确的数学常数与物理模型。
Italiano	Scientific Vision	Fornire costanti matematiche precise per il transito lunare.
🛠 Installation | Installation | 安装 | Installazione

To install the package from the source directory containing setup.py:

Terminal / Command Prompt:
Bash

# General Installation
pip install .

# Developer (Editable) Mode
pip install -e .

🚀 How to Run | Comment Exécuter | 如何运行 | Come Eseguire
1. The Core Logic (English)

Import the assets to calculate trajectory based on your GPS and oxygen needs.
2. Exemple de Code (Français)

Utilisez le module pour calculer l'angle d'attaque et la consommation d'oxygène.
3. 代码示例 (Chinese)

使用此脚本计算基于GPS位置的发射轨迹及维持生命所需的电力存储。
4. Esempio di Codice (Italiano)

Utilizza questo script per calcolare la traiettoria e la capacità elettrica necessaria.
💻 Full Code Implementation Example
Python

import MoonMath.trajectory as traj
import MoonMath.life_support as life
from datetime import datetime

# --- SETTINGS / PARAMÈTRES / 设置 / PARAMETRI ---
GPS_LAT = 28.5721  # Cape Canaveral
GPS_LON = -80.648
CREW = 3
DAYS = 10

# --- INITIALIZATION ---
# 
planner = traj.MissionPlanner(GPS_LAT, GPS_LON)
lss = life.LifeSupportSystem(crew_count=CREW, mission_duration_days=DAYS)

# --- COMPUTATION ---
physics = planner.compute_trajectory_vectors()
resources = lss.atmospheric_control(cabin_volume_m3=35)
power = lss.power_consumption()

# --- RESULTS / RÉSULTATS / 结果 / RISULTATI ---
print(f"Angle of Attack: {physics['launch_azimuth_deg']:.2f}°")
print(f"Oxygen Needed: {resources['o2_storage_required_kg']} kg")
print(f"Power Capacity: {power['total_energy_kwh']} kWh")

📚 Key Constants | Constantes Clés | 关键常数 | Costanti Chiave

The "MoonMath" engine relies on integrated metamorphic assets:

    Gravity (G): 6.67430×10−11 m3kg−1s−2

    Escape Velocity: ve​=r2GM​​

    Metabolic O2: 0.84 kg/day/person

🏁 Summary of Evolution

    Phase 1: Install via setup.py.

    Phase 2: Import MoonMath into your Python script.

    Phase 3: Input Earth GPS coordinates.

    Phase 4: Receive precise lunar transit data (Fuel, Oxygen, Radiation, Timing).
