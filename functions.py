import numpy as np 

# Feste Werte aus dem Datenblatt
params = {
    # Stoffwerte
    "rho_W": 998.2,          # Dichte Wasser [kg/m³]
    "mu_W": 1.002e-3,        # dynamische Viskosität [Pa*s]
    "M_Fe": 55.85,           # Molmasse Eisen [g/mol]
    "M_FeOH3": 106.87,       # Molmasse Fe(OH)3 [g/mol]
    "rho_FeOH3": 3800.0,     # Dichte Fe(OH)3 als Reinstoff [kg/m³]
    "d_prim_um": 0.2,        # Größe der Primärpartikel [µm]
    "D_f": 2.3,              # Struktur der Flocke [-], nur für Ansatz mit Porosität

    # Anlage CE 586
    "A_proj": 0.26,          # projizierte Absetzfläche Lamellenpaket [m²]
    "V_LK": 0.040,           # Nennvolumen Lamellenklärer [m³]
    "Q_dos_max": 2.1,        # max. Förderstrom Dosierpumpe [L/h]

    # Rührkessel (idealvermischt)
    "V_R": 0.045,            # Volumen [m³]
    "d_R": 0.10,             # Rührerdurchmesser [m]
    "Ne": 0.35,              # Newton-Zahl [-]

    # Stoffsystem
    "c_Fe_roh": 10.0,        # Eisen im Rohwasser [mg Fe/L]
    "c_Fe_FM": 1035.0,       # Eisengehalt der FeCl3-Lösung [mg Fe/L]
}
