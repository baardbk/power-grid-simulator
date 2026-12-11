import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from network.grid_model import create_grid
from protection.overcurrent import check_overcurrent
from network.grid_model import apply_fault
import pandapower as pp

def run_protection_check(net):
    # Plukkstrøm satt til 80% av max_i_ka for hver linje
    results = []
    
    for idx, line in net.line.iterrows():
        I_measured = net.res_line.at[idx, "i_ka"]
        I_pickup = line["max_i_ka"] * 0.8
        
        result = check_overcurrent(
            line_name=line["name"],
            I_measured=I_measured,
            I_pickup=I_pickup,
            TMS=0.3
        )
        results.append(result)
    
    return results

if __name__ == "__main__":
    net = create_grid()
    pp.runpp(net)
    
    results = run_protection_check(net)
    for r in results:
        print(r)

    print("\n--- FEIL PÅ UNDERSTASJON 2 ---")
    net2 = create_grid()
    apply_fault(net2, bus_idx=4)
    pp.runpp(net2)
    results_fault = run_protection_check(net2)
    for r in results_fault:
        print(r)