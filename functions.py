import numpy as np

# Feste Werte aus dem Datenblatt
p = {
    # Allgemein 
    "g": 9.81,                # [m/s**2]

    # Stoffwerte
    "rho_W": 998.2,          # Dichte Wasser [kg/m³]
    "mu_W": 1.002e-3,        # dynamische Viskosität [Pa*s]
    "M_Fe": 55.85,           # Molmasse Eisen [g/mol]
    "M_FeOH3": 106.87,       # Molmasse Fe(OH)3 [g/mol]
    "rho_FeOH3": 3800.0,     # Dichte Fe(OH)3 als Reinstoff [kg/m³]
    "d_prim_um": 0.2,        # Größe der Primärpartikel [µm]
    "D_f": 2.3,              # Struktur der Flocke [-], nur für Ansatz mit Porosität

    # Anlage 
    "A_proj": 0.26,          # projizierte Absetzfläche Lamellenpaket [m²]
    "n_L": 6,                # Anzahl der Lamellen
    "alpha": 60,             # Neigungswinkel der Lamellen [°]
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

# # Berechnung: Länge der Lamelle (mit Annahme: quadratsiche Lamellen)
# L = np.sqrt(p["A_proj"] / (p["n_L"] * np.cos(np.radians(p["alpha"]))))
# p["L"] = L

# # Berechnung h (vertikale Höhe zwischen den Lamellen) 
# h = 5
# p["h"] = h

# Funktion für Abscheidebedingungen
def Abd(Q, A_proj=p["A_proj"], rho_P=p["rho_FeOH3"], rho_W=p["rho_W"], g=p["g"],
        mu=p["mu_W"]): 
    w_st = Q/A_proj
    x_st = np.sqrt(18 * mu * w_st / ((rho_P - rho_W) * g))
    return x_st



