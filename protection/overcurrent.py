import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def calculate_trip_time(I_measured, I_pickup, TMS=1.0):
    if I_measured < I_pickup:
        return None  # Ikke utløsing
    
    k = 0.14
    a = 0.02
    
    ratio = I_measured / I_pickup
    t = (k / (ratio**a - 1)) * TMS
    return t

def check_overcurrent(line_name, I_measured, I_pickup, TMS=1.0):
    trip_time = calculate_trip_time(I_measured, I_pickup, TMS)
    
    if trip_time is None:
        return {
            "line": line_name,
            "status": "Normal",
            "I_measured_ka": I_measured,
            "trip_time_s": None
        }
    else:
        return {
            "line": line_name,
            "status": "UTLØSER",
            "I_measured_ka": I_measured,
            "trip_time_s": round(trip_time, 3)
        }
    
if __name__ == "__main__":

    res1 = check_overcurrent("Testlinje 1",I_measured = 0.15, I_pickup=0.2, TMS=0.1)
    print(res1)
    res2 = check_overcurrent("Testlinje 1",I_measured = 2, I_pickup=0.2, TMS=0.1)
    print(res2)


