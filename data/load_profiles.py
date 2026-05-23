import numpy as np

def get_daily_load_profile():
    # 24 timers profil, én verdi per time
    # Verdiene er skalafaktorer relativt til nominell last
    hours = np.arange(24)
    profile = np.array([
        0.5, 0.45, 0.4, 0.4, 0.45, 0.6,   # 00-05: natt
        0.8, 1.0, 1.0, 0.9, 0.85, 0.85,    # 06-11: morgen
        0.8, 0.8, 0.85, 0.9, 0.95, 1.0,    # 12-17: dag
        1.0, 0.95, 0.85, 0.75, 0.65, 0.55  # 18-23: kveld
    ])
    return hours, profile

def get_wind_profile():
    # Tilfeldig vindprofil med realistisk variasjon
    np.random.seed(42) # holder oss til seed 42 så den tilsynelatende "tilfeldige" variasjonen er reproduserbar
    hours = np.arange(24)
    wind = np.clip(np.random.normal(0.6, 0.2, 24), 0.1, 1.0)
    return hours, wind

import matplotlib.pyplot as plt

if __name__ == "__main__":
    hours, load = get_daily_load_profile()
    hours_w, wind = get_wind_profile()

    plt.figure(figsize=(10, 4))
    plt.plot(hours, load, label="Lastprofil", marker="o")
    plt.plot(hours_w, wind, label="Vindprofil", marker="s")
    plt.xlabel("Time")
    plt.ylabel("Skalafaktor (pu)")
    plt.title("24-timers last- og vindprofil")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()