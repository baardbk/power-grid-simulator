import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import datetime
import pandapower as pp
from protection.protection_check import run_protection_check
from network.grid_model import apply_fault
from network.grid_model import create_grid
from iec61850.publisher import create_mqtt_client, publish_goose_event


def isolate_fault(net):
    results = run_protection_check(net)
    
    # Finn alle linjer som utløser
    tripping = [r for r in results if r["status"] == "UTLØSER"]
    
    if not tripping:
        print("Ingen feil detektert.")
        return
    
    # Sorter etter utløsingstid - korteste tid utløser først
    tripping.sort(key=lambda x: x["trip_time_s"])
    
    # Første utløser isolerer feilen
    first_trip = tripping[0]
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mqtt_client = create_mqtt_client()
    publish_goose_event(mqtt_client, first_trip["line"], first_trip["trip_time_s"], first_trip["I_measured_ka"])
    mqtt_client.disconnect()
    # Finn linjeindeks og koble ut
    line_idx = net.line[net.line["name"] == first_trip["line"]].index[0]
    net.line.at[line_idx, "in_service"] = False
    
    print(f"[{timestamp}] FEIL DETEKTERT")
    print(f"[{timestamp}] Linje {first_trip['line']} utløser etter {first_trip['trip_time_s']} sekunder")
    print(f"[{timestamp}] Isolerer {first_trip['line']} - kobler ut")
    
    return net

if __name__ == "__main__":
    net = create_grid()
    apply_fault(net, bus_idx=4)
    pp.runpp(net)
    print(net.res_bus[["vm_pu", "va_degree"]])
    print(net.res_ext_grid)
    isolate_fault(net)
    pp.runpp(net)
    print(net.res_bus[["vm_pu", "va_degree"]])
    print(net.res_ext_grid)
