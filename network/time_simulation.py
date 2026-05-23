import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandapower as pp
import numpy as np
from network.grid_model import create_grid
from data.load_profiles import get_daily_load_profile, get_wind_profile

def run_time_simulation():
    net = create_grid()
    hours, load_profile = get_daily_load_profile()
    hours_w, wind_profile = get_wind_profile()
    
    results = []
    
    for hour in range(24):
        # Oppdater laster
        net.load.at[0, "p_mw"] = 5.0 * load_profile[hour]
        net.load.at[1, "p_mw"] = 8.0 * load_profile[hour]
        net.load.at[2, "p_mw"] = 4.0 * load_profile[hour]
        
        # Oppdater vindpark
        net.sgen.at[0, "p_mw"] = 6.0 * wind_profile[hour]
        
        # Kjør lastflyt
        pp.runpp(net)
        
        # Lagre resultater
        results.append({
            "hour": hour,
            "load_scale": load_profile[hour],
            "wind_scale": wind_profile[hour],
            "v_us3_pu": net.res_bus.at[5, "vm_pu"],
            "v_us1_pu": net.res_bus.at[3, "vm_pu"],
            "slack_mw": net.res_ext_grid.at[0, "p_mw"]
        })
    
    return results

if __name__ == "__main__":
    results = run_time_simulation()
    
    print(f"{'Time':>4} {'Last':>6} {'Vind':>6} {'V_US3':>7} {'Slack MW':>9}")
    print("-" * 40)
    for r in results:
        print(f"{r['hour']:>4} {r['load_scale']:>6.2f} {r['wind_scale']:>6.2f} {r['v_us3_pu']:>7.4f} {r['slack_mw']:>9.2f}")