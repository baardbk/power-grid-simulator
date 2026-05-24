import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import matplotlib.pyplot as plt
from network.time_simulation import run_time_simulation

def plot_results(results):
    hours = [r["hour"] for r in results]
    v_us3 = [r["v_us3_pu"] for r in results]
    load = [r["load_scale"] for r in results]

    fig, ax1 = plt.subplots(figsize=(12, 5))

    ax1.plot(hours, v_us3, color="blue", marker="o", label="Spenning US3 (pu)")
    v_us1 = [r["v_us1_pu"] for r in results]
    ax1.plot(hours, v_us1, color="green", marker="s", label="Spenning US1 (pu)")
    ax1.axhline(y=0.90, color="red", linestyle="--", label="Nedre grense (0.90 pu)")
    ax1.set_xlabel("Time")
    ax1.set_ylabel("Spenning (pu)", color="blue")
    ax1.set_ylim(0.85, 1.05)

    ax2 = ax1.twinx()
    ax2.fill_between(hours, load, alpha=0.1, color="gray", label="Lastprofil")
    ax2.set_ylabel("Lastskala", color="gray")
    ax2.set_ylim(0, 1.5)

    fig.legend(loc="upper right", bbox_to_anchor=(0.88, 0.88))
    plt.title("Spenningsforløp Understasjon 3 over 24 timer")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    results = run_time_simulation()
    plot_results(results)
    
